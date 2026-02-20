"""
Simple example demonstrating TrustScore weighted scoring system
"""
import sys
sys.path.append('.')

from services.trustscore_calculator import calculate_trustscore

print("=" * 70)
print("TRUSTSCORE WEIGHTED SCORING SYSTEM")
print("=" * 70)

# Example profile
profile_text = """
I am a senior software engineer with 8 years of experience building 
scalable web applications. I specialize in Python, JavaScript, and 
cloud architecture using AWS. Throughout my career, I have led multiple 
teams to deliver high-impact projects, including a microservices platform 
that serves over 5 million users daily. I'm proficient in React, Django, 
PostgreSQL, and Docker. My approach focuses on clean code, test-driven 
development, and continuous improvement. I've mentored 15+ junior developers 
and contributed to several open-source projects.
"""

claimed_domain = "Software Engineering"
claimed_skills = ["Python", "JavaScript", "React", "Django", "AWS"]

print(f"\n📝 Profile Text:")
print(f"   {profile_text.strip()[:150]}...")

print(f"\n🎯 Claimed Information:")
print(f"   Domain: {claimed_domain}")
print(f"   Skills: {', '.join(claimed_skills)}")

# Calculate TrustScore
print(f"\n⚙️  Calculating TrustScore...")
result = calculate_trustscore(profile_text, claimed_domain, claimed_skills)

# Display results
print(f"\n{'='*70}")
print(f"RESULTS")
print(f"{'='*70}")

print(f"\n🏆 FINAL SCORE: {result['final_score']:.3f} ({result['final_score']*100:.1f}%)")
print(f"   Grade: {result['grade']}")
print(f"   Risk Level: {result['risk_level']}")

# Visual score bar
score = result['final_score']
bar_length = int(score * 50)
bar = "█" * bar_length + "░" * (50 - bar_length)
print(f"\n   [{bar}]")
print(f"   0%                      50%                     100%")

# Component breakdown
print(f"\n📊 COMPONENT BREAKDOWN:")
print(f"{'='*70}")

components = result['components']
for comp_name, comp_data in components.items():
    name = comp_name.replace('_', ' ').title()
    score = comp_data['score']
    weight = comp_data['weight']
    contribution = comp_data['contribution']
    
    print(f"\n{name}")
    print(f"   Weight: {weight*100:.0f}% | Score: {score:.3f} | Contribution: {contribution:.3f}")
    
    # Component bar
    comp_bar_length = int(score * 40)
    comp_bar = "█" * comp_bar_length + "░" * (40 - comp_bar_length)
    print(f"   [{comp_bar}]")

# Detailed metrics
print(f"\n{'='*70}")
print(f"DETAILED METRICS")
print(f"{'='*70}")

print(f"\n1️⃣  Profile Authenticity:")
auth = components['profile_authenticity']['details']
print(f"   • Length Score: {auth['length_score']:.3f} (Word Count: {auth['word_count']})")
print(f"   • Sentiment Score: {auth['sentiment_score']:.3f}")
print(f"   • Domain Score: {auth['domain_score']:.3f}")

print(f"\n2️⃣  Skill Consistency:")
skill = components['skill_consistency']['details']
print(f"   • Detection Score: {skill['detection_score']:.3f}")
print(f"   • Avg Confidence: {skill['avg_confidence']:.3f}")
print(f"   • Match Score: {skill['match_score']:.3f}")
print(f"   • Total Skills Found: {skill['total_skills']}")

print(f"\n3️⃣  Content Quality:")
quality = components['content_quality']['details']
print(f"   • Structure Score: {quality['structure_score']:.3f}")
print(f"   • Length Quality: {quality['length_quality']:.3f}")
print(f"   • Diversity: {quality['diversity']:.3f}")
print(f"   • Sentence Count: {quality['sentence_count']}")

print(f"\n4️⃣  AI Probability Risk:")
ai = components['ai_risk']['details']
print(f"   • AI Probability: {ai['ai_probability']:.3f}")
print(f"   • Classification: {ai['classification']}")
print(f"   • Confidence: {ai['confidence']}")

print(f"\n5️⃣  Behavioral Patterns:")
behavioral = components['behavioral_patterns']['details']
print(f"   • Engagement Score: {behavioral['engagement_score']:.3f}")
print(f"   • Action Score: {behavioral['action_score']:.3f}")
print(f"   • Specificity Score: {behavioral['specificity_score']:.3f}")
print(f"   • First Person Ratio: {behavioral['first_person_ratio']:.3f}")

# Recommendations
print(f"\n{'='*70}")
print(f"💡 RECOMMENDATIONS")
print(f"{'='*70}")
for rec in result['recommendations']:
    print(f"   • {rec}")

print(f"\n{'='*70}")
print(f"\n✅ TrustScore calculation complete!")
print(f"\nWeighting Formula:")
print(f"   Final Score = (Authenticity × 30%) + (Skills × 25%) +")
print(f"                 (Quality × 20%) + (AI Risk × 15%) + (Behavioral × 10%)")
print(f"\n{'='*70}")
