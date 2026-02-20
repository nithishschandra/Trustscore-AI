"""
Simple example demonstrating topic modeling and domain detection
"""
import sys
sys.path.append('.')

from services.topic_modeling import analyze_topic_domain

print("=" * 70)
print("TOPIC MODELING & DOMAIN DETECTION EXAMPLE")
print("=" * 70)

# Example 1: Software Engineer Profile
print("\n📝 Example 1: Software Engineer Profile")
print("-" * 70)

text1 = """
I am a senior software engineer with 8 years of experience in building 
scalable web applications. Expert in Python, Java, and system design. 
I have developed multiple microservices architectures and implemented 
efficient algorithms for data processing. Strong background in code 
optimization and debugging complex systems.
"""

claimed1 = "Software Engineering"

result1 = analyze_topic_domain(text1, claimed1)

print(f"Claimed Domain: {claimed1}")
print(f"\n🎯 Detected Domains:")
for i, domain in enumerate(result1['detected_domains'][:3], 1):
    print(f"   {i}. {domain['domain']:25} | Confidence: {domain['confidence']:.3f}")

print(f"\n📊 Extracted Topics:")
for i, topic in enumerate(result1['topics'], 1):
    print(f"   Topic {i}: {', '.join(topic[:5])}")

print(f"\n🔍 Domain Match Analysis:")
print(f"   Primary Domain: {result1['primary_domain']}")
print(f"   Mismatch: {result1['mismatch_percentage']}%")
print(f"   {result1['interpretation']}")

# Visual mismatch indicator
mismatch = result1['mismatch_percentage']
match_pct = 100 - mismatch
bar_length = int(match_pct / 2)
bar = "█" * bar_length + "░" * (50 - bar_length)
print(f"\n   Match Quality:")
print(f"   [{bar}]")
print(f"   0%                      50%                     100%")

# Example 2: Mismatch Case
print("\n" + "=" * 70)
print("\n📝 Example 2: Domain Mismatch")
print("-" * 70)

text2 = """
I am a graphic designer specializing in brand identity and visual design.
Expert in Adobe Creative Suite including Photoshop, Illustrator, and InDesign.
I create compelling visual narratives through typography, color theory, and 
composition. My portfolio includes logo design, marketing materials, and 
social media graphics.
"""

claimed2 = "Software Engineering"

result2 = analyze_topic_domain(text2, claimed2)

print(f"Claimed Domain: {claimed2}")
print(f"\n🎯 Detected Domains:")
for i, domain in enumerate(result2['detected_domains'][:3], 1):
    print(f"   {i}. {domain['domain']:25} | Confidence: {domain['confidence']:.3f}")

print(f"\n🔍 Domain Match Analysis:")
print(f"   Primary Domain: {result2['primary_domain']}")
print(f"   Mismatch: {result2['mismatch_percentage']}%")
print(f"   {result2['interpretation']}")

mismatch = result2['mismatch_percentage']
match_pct = 100 - mismatch
bar_length = int(match_pct / 2)
bar = "█" * bar_length + "░" * (50 - bar_length)
print(f"\n   Match Quality:")
print(f"   [{bar}]")
print(f"   0%                      50%                     100%")

# Example 3: Multiple Domain Detection
print("\n" + "=" * 70)
print("\n📝 Example 3: Multi-Domain Profile")
print("-" * 70)

text3 = """
Full-stack developer with expertise in both frontend and backend technologies.
I build web applications using React and Node.js, deploy them using Docker and 
Kubernetes, and implement CI/CD pipelines. Also experienced in database design 
with PostgreSQL and MongoDB.
"""

result3 = analyze_topic_domain(text3)

print(f"\n🎯 Detected Domains:")
for i, domain in enumerate(result3['detected_domains'], 1):
    print(f"   {i}. {domain['domain']:25} | Confidence: {domain['confidence']:.3f}")

print(f"\n💡 Suggested Primary Domain: {result3['primary_domain']}")

print("\n" + "=" * 70)
print("\n📈 Summary:")
print("   • LDA extracts dominant topics from text")
print("   • BERT embeddings detect professional domains")
print("   • Mismatch % shows alignment with claimed domain")
print("   • Lower mismatch = Better alignment")
print("\n" + "=" * 70)
