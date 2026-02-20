"""
Simple example demonstrating skill extraction
"""
import sys
sys.path.append('.')

from services.skill_extraction import extract_skills, analyze_skills, get_skill_confidence

# Example profile text
profile_text = """
I am a Full Stack Developer with 7 years of experience in building scalable web applications.

Technical Skills:
- Languages: Python, JavaScript, TypeScript, Java
- Frontend: React, Vue.js, Angular
- Backend: Django, Flask, Node.js, Express
- Databases: PostgreSQL, MongoDB, Redis
- Cloud: AWS (EC2, S3, Lambda), Docker, Kubernetes
- ML/AI: TensorFlow, PyTorch, scikit-learn, NLP
- Tools: Git, Jenkins, JIRA

I'm expert in Python and Django, proficient with React and AWS.
"""

print("=" * 70)
print("SKILL EXTRACTION EXAMPLE")
print("=" * 70)

# Analyze skills
result = analyze_skills(profile_text)

print(f"\n📊 Analysis Results:")
print(f"   Total Skills Found: {result['total_skills']}")

print(f"\n🎯 Top 10 Skills:")
for i, skill in enumerate(result['top_skills'], 1):
    print(f"   {i:2}. {skill['skill']:20} | {skill['category']:12} | Confidence: {skill['confidence']:.2f}")

print(f"\n📁 Category Distribution:")
for category, count in sorted(result['categories'].items(), key=lambda x: x[1], reverse=True):
    bar = "█" * count
    print(f"   {category:15} | {bar} ({count})")

print(f"\n🔗 Skill Clusters: {len(result['clusters'])}")
for cluster_name, skills in result['clusters'].items():
    skill_names = [s['skill'] for s in skills[:5]]
    print(f"   • {cluster_name}: {', '.join(skill_names)}")

print(f"\n✓ Verification Examples:")
test_skills = ['Python', 'Django', 'React', 'Ruby', 'Angular']
for skill in test_skills:
    confidence = get_skill_confidence(profile_text, skill)
    status = "✓" if confidence > 0.5 else "✗"
    print(f"   {status} {skill:15} | Confidence: {confidence:.2f}")

print("\n" + "=" * 70)
