

class SimpleSentimentAnalyzer:
    def __init__(self):
        # Pre-defined word lists
        self.positive_words = {
            'good', 'great', 'excellent', 'awesome', 'fantastic',
            'wonderful', 'amazing', 'love', 'like', 'happy',
            'joy', 'pleased', 'delighted', 'best', 'perfect',
            'superb', 'outstanding', 'brilliant', 'nice', 'cool'
        }
        
        self.negative_words = {
            'bad', 'terrible', 'awful', 'horrible', 'worst',
            'hate', 'dislike', 'angry', 'sad', 'unhappy',
            'poor', 'disappointing', 'annoying', 'boring',
            'stupid', 'useless', 'waste', 'problem', 'issue'
        }
        
        self.neutral_words = {
            'okay', 'average', 'normal', 'regular', 'standard',
            'fine', 'decent', 'acceptable', 'moderate', 'neutral'
        }
    
    def analyze_sentence(self, text):
        """Analyze sentiment of a single sentence."""
        text = text.lower()
        words = text.split()
        
        pos_count = sum(1 for word in words if word in self.positive_words)
        neg_count = sum(1 for word in words if word in self.negative_words)
        neu_count = sum(1 for word in words if word in self.neutral_words)
        
        total = pos_count + neg_count + neu_count
        
        if total == 0:
            return "neutral"
        
        if pos_count > neg_count and pos_count > neu_count:
            return "positive"
        elif neg_count > pos_count and neg_count > neu_count:
            return "negative"
        elif neu_count > pos_count and neu_count > neg_count:
            return "neutral"
        else:
            if pos_count == neg_count:
                return "neutral"
            elif pos_count > 0:
                return "slightly positive"
            else:
                return "slightly negative"
    
    def analyze_text(self, text):
        """Analyze longer text with multiple sentences."""
        sentences = self._split_into_sentences(text)
        results = []
        
        for sentence in sentences:
            sentiment = self.analyze_sentence(sentence)
            results.append((sentence[:50] + "...", sentiment))
        
        return results
    
    def _split_into_sentences(self, text):
        """Simple sentence splitter."""
        import re
        sentences = re.split(r'[.!?]+', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def add_custom_words(self, positive=[], negative=[], neutral=[]):
        """Allow user to add custom words."""
        self.positive_words.update(positive)
        self.negative_words.update(negative)
        self.neutral_words.update(neutral)


def main():
    print("=" * 50)
    print("SIMPLE SENTIMENT ANALYZER")
    print("=" * 50)
    
    analyzer = SimpleSentimentAnalyzer()
    
    # Add some custom words
    analyzer.add_custom_words(
        positive=['excited', 'thrilled'],
        negative=['frustrated', 'disappointed']
    )
    
    while True:
        print("\n1. Analyze a sentence")
        print("2. Analyze a paragraph")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ")
        
        if choice == '1':
            text = input("\nEnter a sentence: ")
            sentiment = analyzer.analyze_sentence(text)
            print(f"\nSentiment: {sentiment.upper()}")
            print(f"Analysis: '{text[:30]}...' is {sentiment}")
            
        elif choice == '2':
            print("\nEnter your text (press Enter twice when done):")
            lines = []
            while True:
                line = input()
                if line == "":
                    if lines:
                        break
                    else:
                        continue
                lines.append(line)
            
            text = "\n".join(lines)
            results = analyzer.analyze_text(text)
            
            print("\n" + "=" * 50)
            print("SENTIMENT ANALYSIS RESULTS")
            print("=" * 50)
            
            for sentence, sentiment in results:
                print(f"\n{sentence}")
                print(f"→ {sentiment.upper()}")
        
        elif choice == '3':
            print("\nGoodbye!")
            break
        
        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()