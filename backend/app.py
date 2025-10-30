from flask import Flask, request, jsonify, render_template,redirect,url_for
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import random, json, os
from models import db, Candidate
# from behavioral_analyzer import BehavioralAnalyzer

app = Flask(
    __name__,
    template_folder='../frontend/templates',
    static_folder='../frontend'
)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()
    os.makedirs('video_storage', exist_ok=True)

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/register', methods=['POST'])
def register():
    try:
        data = request.json
        candidate = Candidate(
            email=data['email'],
            password=data['password']
        ) 
        db.session.add(candidate)
        db.session.commit()
        return jsonify({'message': 'Registered successfully', 'id': candidate.id})
    except Exception as e:
        db.session.rollback()
        if 'UNIQUE constraint failed: candidate.email' in str(e):
            return jsonify({'message': 'Email already exists. Please use a different email or try logging in.'}), 400
        else:
            return jsonify({'message': 'Registration failed. Please try again.'}), 500

@app.route('/details/<int:id>', methods=['POST'])
def save_details(id):
    data = request.json
    candidate = Candidate.query.get(id)
    candidate.name = data['name']
    candidate.mobile = data['mobile']
    candidate.skills = data['skills']
    db.session.commit()

    # Notify HR
    return jsonify({'message': 'Details saved successfully'})

@app.route('/get_questions', methods=['GET'])
def get_questions():
    with open('questions.json') as f:
        data = json.load(f)
        questions = data.get('questions', data)
    selected = random.sample(questions, min(3, len(questions)))
    return jsonify({ 'questions': selected })

@app.route('/submit_aptitude/<int:id>', methods=['POST'])
def submit_aptitude(id):
    try:
        data = request.json
        score = data['score']
        print(f"Received score: {score} for candidate ID: {id}")
        
        candidate = Candidate.query.get(id)
        if not candidate:
            print(f"Candidate with ID {id} not found")
            return jsonify({'error': 'Candidate not found'}), 404
            
        candidate.aptitude_score = score
        candidate.aptitude_completed = True
        db.session.commit()
        
        print(f"Successfully saved score {score} for candidate {candidate.name}")
        return jsonify({'message': 'Aptitude score recorded successfully!', 'score': score})
        
    except Exception as e:
        print(f"Error in submit_aptitude: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500



@app.route('/candidate-form')
def candidate_form():
    return app.send_static_file('candidate_form.html')

@app.route('/aptitude-test')
def aptitude_test():
    return app.send_static_file('aptitude_test.html')

@app.route('/track_tab_switch/<int:id>', methods=['POST'])
def track_tab_switch(id):
    """Track tab switching for security"""
    try:
        candidate = Candidate.query.get(id)
        if candidate:
            candidate.tab_switches += 1
            db.session.commit()
            print(f"Tab switch detected for candidate {id}. Total switches: {candidate.tab_switches}")
            return jsonify({'message': 'Tab switch recorded', 'total_switches': candidate.tab_switches})
        return jsonify({'error': 'Candidate not found'}), 404
    except Exception as e:
        print(f"Error tracking tab switch: {e}")
        return jsonify({'error': 'Failed to track tab switch'}), 500

@app.route('/next-round')
def next_round():
    return render_template('next_round.html')

# Coding Round Routes
@app.route('/coding-round')
def coding_round():
    return app.send_static_file('coding_questions.html')

@app.route('/get_coding_questions', methods=['GET'])
def get_coding_questions():
    with open('coding_questions.json') as f:
        data = json.load(f)
        # data is already a list, not a dict with 'questions' key
        all_questions = data if isinstance(data, list) else data.get('questions', [])
        # Select 3 random questions for each candidate
        selected_questions = random.sample(all_questions, min(3, len(all_questions)))
    return jsonify({'questions': selected_questions})

@app.route('/submit_coding/<int:id>', methods=['POST'])
def submit_coding(id):
    try:
        data = request.json
        score = data['score']
        print(f"Received coding score: {score} for candidate ID: {id}")
        
        candidate = Candidate.query.get(id)
        if not candidate:
            print(f"Candidate with ID {id} not found")
            return jsonify({'error': 'Candidate not found'}), 404
            
        candidate.coding_score = score
        candidate.coding_completed = True
        db.session.commit()
        
        print(f"Successfully saved coding score {score} for candidate {candidate.name}")
        return jsonify({'message': 'Coding score recorded successfully!', 'score': score})
        
    except Exception as e:
        print(f"Error in submit_coding: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/coding-round-completed')
def coding_round_completed():
    return render_template('coding_round_completed.html')

# Behavioral Round Routes
@app.route('/behavioral-round')
def behavioral_round():
    return app.send_static_file('behavioral_assessment.html')

@app.route('/get_behavioral_questions', methods=['GET'])
def get_behavioral_questions():
    with open('behavioral_questions.json') as f:
        data = json.load(f)
        # Return all 15 questions (5 MCQ + 10 written)
        return jsonify({'questions': data})

@app.route('/submit_behavioral/<int:id>', methods=['POST'])
def submit_behavioral(id):
    try:
        data = request.json
        responses = data['responses']
        print(f"Received behavioral responses for candidate ID: {id}")
        
        candidate = Candidate.query.get(id)
        if not candidate:
            print(f"Candidate with ID {id} not found")
            return jsonify({'error': 'Candidate not found'}), 404
        
        # Analyze responses using AI
        # analyzer = BehavioralAnalyzer()
        
        # Separate MCQ and written responses
        mcq_responses = {}
        written_responses = {}
        
        with open('behavioral_questions.json') as f:
            questions = json.load(f)
        
        for question in questions:
            q_id = str(question['id'])
            if q_id in responses:
                if question['type'] == 'mcq':
                    mcq_responses[q_id] = responses[q_id]
                else:
                    written_responses[q_id] = responses[q_id]
        
        # Perform AI analysis
        # score, analysis = analyzer.analyze_responses(mcq_responses, written_responses)
        score, analysis = 85, "Demo analysis - AI integration pending"
        
        # Save to database
        candidate.behavioral_score = score
        candidate.behavioral_completed = True
        candidate.behavioral_analysis = analysis
        db.session.commit()
        
        print(f"Successfully saved behavioral score {score} for candidate {candidate.name}")
        print(f"Analysis: {analysis[:100]}...")
        
        return jsonify({
            'message': 'Behavioral assessment completed successfully!', 
            'score': score,
            'analysis': analysis
        })
        
    except Exception as e:
        print(f"Error in submit_behavioral: {str(e)}")
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/assessment-completed')
def assessment_completed():
    return render_template('assessment_completed.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)

