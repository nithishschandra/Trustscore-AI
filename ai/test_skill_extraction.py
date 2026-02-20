#!/usr/bin/env python
"""
Test script for skill extraction service
"""
import sys
sys.path.append('.')

from services.skill_extraction import extract_skills, analyze_skills, get_skill_confidence

# Test text samples
test_texts = [
    """
    I am a senior software engineer with 5 years of experience in Python and JavaScript.
    Expert in React, Django, and PostgreSQL. Proficient with AWS, Docker, and Kubernetes.
    Strong background in machine learning using TensorFlow and scikit-learn.
    """,
    
    """
    Full-stack developer skilled in Node.js, Express, and MongoDB.
    Experience with Vue.js, TypeScript, and Redis. Familiar with CI/CD using Jenkins and GitLab.
    """,
    
    """
    Data scientist with expertise in deep learning and NLP. 
    Advanced knowledge of PyTorch, Pandas, and NumPy. Experience with Azure ML and GCP.
    """
]

def test_skill_extraction():
    print("=" * 60)
    print("SKILL EXTRACTION TEST")
    print("=" * 60)
    
    for i, text in enumerate(test_texts, 1):
        print(f"\n--- Test Case {i} ---")
        print(f"Text: {text.strip()[:100]}...")
        
        # Analyze skills
        result = analyze_skills(text)
        
        print(f"\nTotal Skills Found: {result['total_skills']}")
        
        print("\nExtracted Skills:")
        for skill in result['top_skills']:
            print(f"  • {skill['skill']:20} | Category: {skill['category']:12} | "
                  f"Confidence: {skill['confidence']:.2f} | Method: {skill['method']}")
        
        print(f"\nCategory Distribution:")
        for category, count in result['categories'].items():
            print(f"  • {category}: {count}")
        
        print(f"\nSkill Clusters: {len(result['clusters'])}")
        for cluster_name, skills in result['clusters'].items():
            skill_names = [s['skill'] for s in skills]
            print(f"  • {cluster_name}: {', '.join(skill_names)}")
        
        print("\n" + "-" * 60)

def test_confidence_scoring():
    print("\n" + "=" * 60)
    print("CONFIDENCE SCORING TEST")
    print("=" * 60)
    
    text = "I have 5 years of experience in Python and expert in Django. Proficient with React."
    skills_to_check = ['Python', 'Django', 'React', 'Java', 'Angular']
    
    print(f"\nText: {text}")
    print("\nConfidence Scores:")
    
    for skill in skills_to_check:
        confidence = get_skill_confidence(text, skill)
        status = "✓ Found" if confidence > 0 else "✗ Not Found"
        print(f"  {status} | {skill:15} | Confidence: {confidence:.2f}")

if __name__ == "__main__":
    print("\n🔍 Testing Skill Extraction Service\n")
    
    try:
        test_skill_extraction()
        test_confidence_scoring()
        
        print("\n" + "=" * 60)
        print("✅ All tests completed successfully!")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
