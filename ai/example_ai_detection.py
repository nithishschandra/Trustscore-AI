"""
Simple example demonstrating AI-generated text detection
"""
import sys
sys.path.append('.')

from services.ai_detection import detect_ai_text

print("=" * 70)
print("AI TEXT DETECTION EXAMPLE")
print("=" * 70)

# Example 1: Human-written text
human_text = """
Hey! I just wanted to share my thoughts on the new project. 
Honestly, I'm super excited but also a bit nervous. Like, there's 
so much to do and the deadline is pretty tight. Maybe we should 
grab coffee tomorrow and brainstorm? Let me know what works for you!
"""

print("\n📝 Example 1: Casual Human Text")
print(f"Text: {human_text.strip()[:80]}...")

result = detect_ai_text(human_text)
print(f"\n🎯 Result: {result['ai_probability']:.1%} AI probability")
print(f"   Classification: {result['classification']}")
print(f"   Confidence: {result['confidence'].upper()}")

# Visual bar
prob = result['ai_probability']
bar_length = int(prob * 40)
bar = "█" * bar_length + "░" * (40 - bar_length)
print(f"\n   [{bar}]")
print(f"   Human                              AI")

# Example 2: AI-generated text
ai_text = """
Artificial intelligence represents a transformative technology that is 
reshaping various industries. The implementation of machine learning 
algorithms enables organizations to process data efficiently. Furthermore, 
the integration of AI systems continues to provide significant benefits 
in terms of automation and decision-making capabilities. These technologies 
are becoming increasingly important in modern business operations.
"""

print("\n" + "=" * 70)
print("\n📝 Example 2: Formal AI-like Text")
print(f"Text: {ai_text.strip()[:80]}...")

result = detect_ai_text(ai_text)
print(f"\n🎯 Result: {result['ai_probability']:.1%} AI probability")
print(f"   Classification: {result['classification']}")
print(f"   Confidence: {result['confidence'].upper()}")

prob = result['ai_probability']
bar_length = int(prob * 40)
bar = "█" * bar_length + "░" * (40 - bar_length)
print(f"\n   [{bar}]")
print(f"   Human                              AI")

# Example 3: Detailed metrics
print("\n" + "=" * 70)
print("\n📊 Detailed Metrics Breakdown:")
print("=" * 70)

metrics = result['metrics']
print(f"\n   Perplexity:     {metrics['perplexity']:8.2f} → Score: {metrics['perplexity_score']:.3f}")
print(f"   Repetition:     {metrics['repetition_score']:8.3f}")
print(f"   Entropy:        {metrics['entropy']:8.3f} → Score: {metrics['entropy_score']:.3f}")
print(f"   Burstiness:     {metrics['burstiness']:8.3f} → Score: {metrics['burstiness_score']:.3f}")

print("\n" + "=" * 70)
print("\n💡 Interpretation:")
print("   • Lower perplexity = More predictable = More AI-like")
print("   • Higher repetition = More AI-like")
print("   • Lower entropy = Less varied = More AI-like")
print("   • Lower burstiness = More uniform = More AI-like")
print("\n" + "=" * 70)
