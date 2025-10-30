#!/usr/bin/env python3
"""
Database Viewer Script
View all candidate data in a clear, readable format
"""

import sqlite3
from datetime import datetime

def view_database():
    try:
        # Connect to database
        conn = sqlite3.connect('instance/database.db')
        cursor = conn.cursor()
        
        print("=" * 80)
        print("📊 COMPREHENSIVE ASSESSMENT DATABASE VIEWER")
        print("=" * 80)
        
        # Get all candidates
        cursor.execute('''
            SELECT id, email, password, name, mobile, skills,
                   aptitude_score, aptitude_completed, 
                   coding_score, coding_completed,
                   behavioral_score, behavioral_completed, behavioral_analysis,
                   tab_switches, created_at
            FROM candidate
            ORDER BY id
        ''')
        
        candidates = cursor.fetchall()
        
        if not candidates:
            print("❌ No candidates found in database")
            return
        
        print(f"📋 Total Candidates: {len(candidates)}")
        print("=" * 80)
        
        for candidate in candidates:
            id_val, email, password, name, mobile, skills, aptitude_score, aptitude_completed, coding_score, coding_completed, behavioral_score, behavioral_completed, behavioral_analysis, tab_switches, created_at = candidate
            
            print(f"\n🆔 CANDIDATE ID: {id_val}")
            print("-" * 40)
            print(f"📧 Email: {email}")
            print(f"🔐 Password: {password}")
            print(f"👤 Name: {name}")
            print(f"📱 Mobile: {mobile}")
            print(f"💻 Skills: {skills}")
            
            # Aptitude test status
            if aptitude_score is not None:
                print(f"🧠 Aptitude Score: {aptitude_score}/3")
                print(f"✅ Aptitude Completed: {'Yes' if aptitude_completed else 'No'}")
            else:
                print(f"🧠 Aptitude Score: Not attempted")
                print(f"❌ Aptitude Completed: No")
            
            # Coding test status
            if coding_score is not None:
                print(f"💻 Coding Score: {coding_score}%")
                print(f"✅ Coding Completed: {'Yes' if coding_completed else 'No'}")
            else:
                print(f"💻 Coding Score: Not attempted")
                print(f"❌ Coding Completed: No")
            
            # Behavioral test status
            if behavioral_score is not None:
                print(f"🎯 Behavioral Score: {behavioral_score}%")
                print(f"✅ Behavioral Completed: {'Yes' if behavioral_completed else 'No'}")
                if behavioral_analysis:
                    print(f"📝 Analysis: {behavioral_analysis[:100]}...")
            else:
                print(f"🎯 Behavioral Score: Not attempted")
                print(f"❌ Behavioral Completed: No")
            
            print(f"🔄 Tab Switches: {tab_switches}")
            print(f"📅 Registered: {created_at}")
            
            # Status summary
            if aptitude_completed and coding_completed and behavioral_completed:
                print(f"🎯 Status: ALL ROUNDS COMPLETED")
            elif aptitude_completed and coding_completed:
                print(f"🎯 Status: APTITUDE + CODING COMPLETED")
            elif aptitude_completed:
                print(f"🎯 Status: APTITUDE COMPLETED")
            elif aptitude_score is None:
                print(f"⏳ Status: REGISTERED ONLY")
            else:
                print(f"⚠️  Status: INCOMPLETE")
            
            print("=" * 80)
        
        # Summary statistics
        print("\n📈 SUMMARY STATISTICS")
        print("-" * 40)
        
        total_candidates = len(candidates)
        completed_aptitude = len([c for c in candidates if c[7]])  # aptitude_completed
        completed_coding = len([c for c in candidates if c[9]])   # coding_completed
        completed_behavioral = len([c for c in candidates if c[11]])  # behavioral_completed
        registered_only = len([c for c in candidates if c[6] is None and c[8] is None and c[10] is None])
        
        print(f"Total Registered: {total_candidates}")
        print(f"Completed Aptitude Tests: {completed_aptitude}")
        print(f"Completed Coding Tests: {completed_coding}")
        print(f"Completed Behavioral Tests: {completed_behavioral}")
        print(f"Registered Only: {registered_only}")
        
        if completed_aptitude > 0:
            aptitude_scores = [c[6] for c in candidates if c[6] is not None]
            avg_aptitude_score = sum(aptitude_scores) / len(aptitude_scores)
            print(f"Average Aptitude Score: {avg_aptitude_score:.2f}/3")
        
        if completed_coding > 0:
            coding_scores = [c[8] for c in candidates if c[8] is not None]
            avg_coding_score = sum(coding_scores) / len(coding_scores)
            print(f"Average Coding Score: {avg_coding_score:.2f}%")
        
        if completed_behavioral > 0:
            behavioral_scores = [c[10] for c in candidates if c[10] is not None]
            avg_behavioral_score = sum(behavioral_scores) / len(behavioral_scores)
            print(f"Average Behavioral Score: {avg_behavioral_score:.2f}%")
        
        print("\n" + "=" * 80)
        print("✅ Database view completed!")
        
    except sqlite3.Error as e:
        print(f"❌ Database error: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if conn:
            conn.close()

def view_specific_candidate(candidate_id):
    try:
        conn = sqlite3.connect('instance/database.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, email, password, name, mobile, skills,
                   aptitude_score, aptitude_completed, 
                   coding_score, coding_completed,
                   behavioral_score, behavioral_completed, behavioral_analysis,
                   tab_switches, created_at
            FROM candidate
            WHERE id = ?
        ''', (candidate_id,))
        
        candidate = cursor.fetchone()
        
        if not candidate:
            print(f"❌ Candidate with ID {candidate_id} not found")
            return
        
        id_val, email, password, name, mobile, skills, aptitude_score, aptitude_completed, coding_score, coding_completed, behavioral_score, behavioral_completed, behavioral_analysis, tab_switches, created_at = candidate
        
        print(f"\n🔍 DETAILED VIEW - CANDIDATE ID: {candidate_id}")
        print("=" * 50)
        print(f"📧 Email: {email}")
        print(f"🔐 Password: {password}")
        print(f"👤 Name: {name}")
        print(f"📱 Mobile: {mobile}")
        print(f"💻 Skills: {skills}")
        print(f"🧠 Aptitude Score: {aptitude_score if aptitude_score is not None else 'Not attempted'}")
        print(f"✅ Aptitude Completed: {'Yes' if aptitude_completed else 'No'}")
        print(f"💻 Coding Score: {coding_score if coding_score is not None else 'Not attempted'}")
        print(f"✅ Coding Completed: {'Yes' if coding_completed else 'No'}")
        print(f"🎯 Behavioral Score: {behavioral_score if behavioral_score is not None else 'Not attempted'}")
        print(f"✅ Behavioral Completed: {'Yes' if behavioral_completed else 'No'}")
        if behavioral_analysis:
            print(f"📝 Behavioral Analysis: {behavioral_analysis}")
        print(f"🔄 Tab Switches: {tab_switches}")
        print(f"📅 Registered: {created_at}")
        
    except sqlite3.Error as e:
        print(f"❌ Database error: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    print("Choose an option:")
    print("1. View all candidates")
    print("2. View specific candidate")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        view_database()
    elif choice == "2":
        candidate_id = input("Enter candidate ID: ").strip()
        try:
            candidate_id = int(candidate_id)
            view_specific_candidate(candidate_id)
        except ValueError:
            print("❌ Please enter a valid candidate ID number")
    else:
        print("❌ Invalid choice. Please run the script again.")