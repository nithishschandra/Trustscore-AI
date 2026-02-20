#!/usr/bin/env python
"""
Test script for TrustScore weighted scoring system
"""
import sys
sys.path.append('.')

from services.trustscore_calculator import calculate_trustscore

# Test profiles
test_profiles = [
    {
        'name': 'Excellent Profile',
        'text': """
        I am a senior software engineer with 8 years of experience building scalable web applications.
        I specialize in Python, JavaScript, and cloud architecture. Throughout my career, I have led 
        multiple teams to deliver high-impact projects, including a microservices platform that serves 
        over 5 million users daily. I'm proficient in React, Django, PostgreSQL, and AWS. My approach 
        focuses on clean code, test-driven development, and continuous improvement. I've mentored 15+ 
        junior developers and contributed to several open-source projects. I hold AWS Solutions Architect 
        certification and regularly speak at tech conferences about system design and best practices.
        """,
        'claimed_domain': 'Software Engineering',
        'claimed_skills': ['Python', 'JavaScript', 'React', 'Django', 'AWS']
    },
    {
        'name': 'Good Profile',
        'text': """
        Software developer with 3 years of experience in web development. I work with JavaScript, 
        Node.js, and React. I have built several web applications and APIs. I enjoy solving problems 
        and learning new technologies. My skills include frontend and backend development.
        """,
        'claimed_domain': 'Web Development',
        'claimed_skills': ['JavaScript', 'Node.js', 'React']
    },
    {
        'name': 'AI-Generated Profile',
        'text': """
        The implementation of software development methodologies has become increasingly important 
        in modern technology organizations. Professionals in this field utilize various programming 
        languages and frameworks to create efficient solutions. The integration of best practices 
        enables teams to deliver high-quality products. Furthermore, the adoption of agile methodologies 
        continues to grow across the industry. These approaches provide significant benefits in terms 
        of productivity and collaboration.
        """,
        'claimed_domain': 'Software Engineering',
        'claimed_skills': ['Programming', 'Agile']
    },
    {
        'name': 'Mismatched Domain',
        'text': """
        I am a graphic designer with 5 years of experience creating visual content. I specialize in 
        Adobe Photoshop, Illustrator, and InDesign. I design logos, marketing materials, and brand 
        identities. My work focuses on typography, color theory, and visual storytelling.
        """,
        'claimed_domain': 'Software Engineering',
        'claimed_skills': ['Python', 'Java']
    },
    {
        'name': 'Short Profile',
        'text': "Developer with experience.",
        'claimed_domain': 'Software Engineering',
        'claimed_skills': []
    }
]

def display_score_bar(score, width=50):
    """Display visual score bar"""
    filled = int(score * width)
    bar = "█" * filled + "░" * (width - filled)
    return bar

def test_trustscore():
    print("=" * 80)
    print("TRUSTSCORE WEIGHTED SCORING SYSTEM TEST")
    print("=" * 80)
    
    for i, profile in enumerate(test_profiles, 1):
        print(f"\n{'='*80}")
        print(f"Test Profile {i}: {profile['name']}")
        print(f"{'='*80}")
        print(f"Text Preview: {profile['text'].strip()[:100]}...")
        print(f"Claimed Domain: {profile['claimed_domain']}")
        print(f"Claimed Skills: {', '.join(profile['claimed_skills']) if profile['claimed_skills'] else 'None'}")
        
        # Calculate TrustScore
        result = calculate_trustscore(
            text=profile['text'],
            claimed_domain=profile['claimed_domain'],
            claimed_skills=profile['claimed_skills']
        )
        
        if 'error' in result:
            print(f"\n❌ Error: {result['error']}")
            continue
        
        # Display final score
        print(f"\n🎯 FINAL TRUSTSCORE")
        print(f"   Score: {result['final_score']:.3f} ({result['final_score']*100:.1f}%)")
        print(f"   Grade: {result['grade']}")
        print(f"   Risk Level: {result['risk_level']}")
        
        # Visual score bar
        bar = display_score_bar(result['final_score'])
        print(f"\n   [{bar}]")
        print(f"   0%                        50%                      100%")
        
        # Component breakdown
        print(f"\n📊 COMPONENT BREAKDOWN")
        components = result['components']
        
        for comp_name, comp_data in components.items():
            name_display = comp_name.replace('_', ' ').title()
            score = comp_data['score']
            weight = comp_data['weight']
            contribution = comp_data['contribution']
            
            print(f"\n   {name_display} ({weight*100:.0f}%)")
            print(f"   Score: {score:.3f} | Contribution: {contribution:.3f}")
            
            # Mini bar
            mini_bar = display_score_bar(score, 30)
            print(f"   [{mini_bar}]")
        
        # Recommendations
        print(f"\n💡 RECOMMENDATIONS")
        for rec in result['recommendations']:
            print(f"   • {rec}")
        
        print(f"\n{'-'*80}")

def test_component_details():
    print("\n" + "=" * 80)
    print("DETAILED COMPONENT ANALYSIS")
    print("=" * 80)
    
    text = """
    I am a senior data scientist with 6 years of experience in machine learning and analytics.
    I specialize in Python, TensorFlow, and statistical modeling. I have built predictive models
    that improved business outcomes by 30%. My expertise includes deep learning, NLP, and data
    visualization using tools like Pandas, NumPy, and Matplotlib.
    """
    
    result = calculate_trustscore(
        text=text,
        claimed_domain='Data Science',
        claimed_skills=['Python', 'TensorFlow', 'Machine Learning']
    )
    
    print(f"\nFinal Score: {result['final_score']:.3f} | Grade: {result['grade']}")
    
    print(f"\n📋 DETAILED METRICS")
    
    for comp_name, comp_data in result['components'].items():
        print(f"\n{comp_name.replace('_', ' ').title()}:")
        details = comp_data['details']
        for key, value in details.items():
            if key != 'score':
                print(f"  • {key}: {value}")

if __name__ == "__main__":
    print("\n🎯 Testing TrustScore Weighted Scoring System\n")
    
    try:
        test_trustscore()
        test_component_details()
        
        print("\n" + "=" * 80)
        print("✅ All tests completed successfully!")
        print("=" * 80 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
