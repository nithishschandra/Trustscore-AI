#!/usr/bin/env python
"""
Test script for topic modeling and domain detection
"""
import sys
sys.path.append('.')

from services.topic_modeling import analyze_topic_domain, detect_domain_from_text

# Test cases
test_cases = [
    {
        'name': 'Software Engineering Profile',
        'text': """
        I am a senior software engineer with 8 years of experience in building scalable 
        applications. Expert in Python, Java, and system design. I have developed multiple 
        microservices architectures and implemented efficient algorithms for data processing.
        Strong background in code optimization and debugging complex systems.
        """,
        'claimed_domain': 'Software Engineering'
    },
    {
        'name': 'Data Science Profile',
        'text': """
        Data scientist specializing in machine learning and predictive analytics. 
        Experienced in building statistical models, data visualization, and extracting 
        insights from large datasets. Proficient with Python, R, and various ML frameworks 
        including TensorFlow and scikit-learn. Strong background in data preprocessing and 
        feature engineering.
        """,
        'claimed_domain': 'Data Science'
    },
    {
        'name': 'Mismatch Example',
        'text': """
        I am a graphic designer with expertise in Adobe Photoshop, Illustrator, and InDesign.
        I create stunning visual designs for marketing campaigns, brand identities, and 
        social media content. My work focuses on color theory, typography, and visual 
        storytelling to engage audiences.
        """,
        'claimed_domain': 'Software Engineering'
    },
    {
        'name': 'DevOps Profile',
        'text': """
        DevOps engineer with strong experience in CI/CD pipelines, Docker, and Kubernetes.
        I automate infrastructure deployment using Terraform and manage cloud resources on AWS.
        Expert in monitoring systems, implementing security best practices, and ensuring 
        high availability of production environments.
        """,
        'claimed_domain': 'DevOps'
    }
]

def test_topic_modeling():
    print("=" * 80)
    print("TOPIC MODELING & DOMAIN DETECTION TEST")
    print("=" * 80)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{'='*80}")
        print(f"Test Case {i}: {test_case['name']}")
        print(f"{'='*80}")
        print(f"Text Preview: {test_case['text'].strip()[:100]}...")
        print(f"Claimed Domain: {test_case['claimed_domain']}")
        
        # Analyze
        result = analyze_topic_domain(test_case['text'], test_case['claimed_domain'])
        
        print(f"\n📊 Detected Topics (LDA):")
        for idx, topic in enumerate(result['topics'], 1):
            print(f"   Topic {idx}: {', '.join(topic[:5])}")
        
        print(f"\n🎯 Detected Domains:")
        for idx, domain in enumerate(result['detected_domains'], 1):
            print(f"   {idx}. {domain['domain']:25} | Confidence: {domain['confidence']:.3f} | "
                  f"Keywords: {domain['keyword_matches']}")
        
        print(f"\n🏆 Primary Domain: {result['primary_domain']} "
              f"(Confidence: {result['primary_confidence']:.3f})")
        
        if 'domain_comparison' in result:
            comp = result['domain_comparison']
            print(f"\n🔍 Domain Comparison:")
            print(f"   Match Found: {'✓ Yes' if comp['match_found'] else '✗ No'}")
            if comp['match_found']:
                print(f"   Match Rank: #{comp['match_rank']}")
                print(f"   Match Confidence: {comp['match_confidence']:.3f}")
            print(f"   Mismatch: {result['mismatch_percentage']}%")
            
            # Visual mismatch bar
            mismatch = result['mismatch_percentage']
            match_pct = 100 - mismatch
            bar_length = int(match_pct / 2)
            bar = "█" * bar_length + "░" * (50 - bar_length)
            print(f"\n   Match Quality:")
            print(f"   [{bar}]")
            print(f"   0%                      50%                     100%")
            
            print(f"\n💡 Interpretation: {result['interpretation']}")
        
        print(f"\n{'-'*80}")

def test_domain_detection_only():
    print("\n" + "=" * 80)
    print("DOMAIN DETECTION ONLY TEST")
    print("=" * 80)
    
    texts = [
        "Full-stack web developer with React and Node.js experience",
        "Cybersecurity analyst specializing in penetration testing",
        "Mobile app developer for iOS and Android platforms",
        "Project manager with Agile and Scrum certification"
    ]
    
    for text in texts:
        print(f"\nText: '{text}'")
        domains = detect_domain_from_text(text)
        print(f"Detected: {domains[0]['domain']} (Confidence: {domains[0]['confidence']:.3f})")

if __name__ == "__main__":
    print("\n🔬 Testing Topic Modeling & Domain Detection\n")
    
    try:
        test_topic_modeling()
        test_domain_detection_only()
        
        print("\n" + "=" * 80)
        print("✅ All tests completed successfully!")
        print("=" * 80 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
