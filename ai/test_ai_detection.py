#!/usr/bin/env python
"""
Test script for AI-generated text detection
"""
import sys
sys.path.append('.')

from services.ai_detection import detect_ai_text

# Test samples
human_text = """
Hey! So I was thinking about this project we discussed last week. 
I'm really excited to get started, but honestly I'm a bit worried about the timeline. 
Like, can we really finish everything by next month? Maybe we should prioritize 
the core features first and then add the fancy stuff later. What do you think?
Also, did you see that email from Sarah? She had some good points about the UI design.
"""

ai_text = """
The implementation of artificial intelligence in modern business operations has become 
increasingly important. Organizations are leveraging AI technologies to enhance efficiency 
and productivity. The integration of machine learning algorithms enables companies to 
process large amounts of data effectively. Furthermore, the adoption of AI-driven solutions 
continues to grow across various industries. These technologies provide significant benefits 
in terms of automation and decision-making capabilities.
"""

mixed_text = """
I've been researching AI detection methods lately. The key factors include perplexity scoring,
which measures how predictable the text is. Lower perplexity often indicates AI-generated content.
Additionally, repetition patterns and entropy calculations play crucial roles. Human writing 
tends to be more varied and less uniform compared to AI-generated text. It's fascinating how 
these metrics can reveal the origin of content!
"""

def test_detection():
    print("=" * 70)
    print("AI TEXT DETECTION TEST")
    print("=" * 70)
    
    test_cases = [
        ("Human-written Text", human_text),
        ("AI-generated Text", ai_text),
        ("Mixed/Uncertain Text", mixed_text)
    ]
    
    for label, text in test_cases:
        print(f"\n{'='*70}")
        print(f"Test: {label}")
        print(f"{'='*70}")
        print(f"Text Preview: {text[:100]}...")
        
        result = detect_ai_text(text)
        
        print(f"\n🎯 Results:")
        print(f"   AI Probability: {result['ai_probability']:.1%}")
        print(f"   Classification: {result['classification']}")
        print(f"   Confidence: {result['confidence'].upper()}")
        
        print(f"\n📊 Detailed Metrics:")
        metrics = result['metrics']
        print(f"   Perplexity:        {metrics['perplexity']:8.2f} → Score: {metrics['perplexity_score']:.3f}")
        print(f"   Repetition:        {metrics['repetition_score']:8.3f}")
        print(f"   Entropy:           {metrics['entropy']:8.3f} → Score: {metrics['entropy_score']:.3f}")
        print(f"   Burstiness:        {metrics['burstiness']:8.3f} → Score: {metrics['burstiness_score']:.3f}")
        
        # Visual indicator
        prob = result['ai_probability']
        bar_length = int(prob * 50)
        bar = "█" * bar_length + "░" * (50 - bar_length)
        print(f"\n   AI Probability Bar:")
        print(f"   Human {bar} AI")
        print(f"   0%                        50%                      100%")

def test_short_texts():
    print("\n" + "=" * 70)
    print("SHORT TEXT TESTS")
    print("=" * 70)
    
    short_texts = [
        "This is a test.",
        "Hello world!",
        "AI is amazing and powerful.",
        "I love programming in Python."
    ]
    
    for text in short_texts:
        result = detect_ai_text(text)
        print(f"\nText: '{text}'")
        print(f"Result: {result['ai_probability']:.1%} - {result.get('reason', result['classification'])}")

if __name__ == "__main__":
    print("\n🤖 Testing AI Text Detection Service\n")
    
    try:
        test_detection()
        test_short_texts()
        
        print("\n" + "=" * 70)
        print("✅ All tests completed!")
        print("=" * 70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
