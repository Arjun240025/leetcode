class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels={'a','e','i','o','u'}
        curr_vowels=0

        #check  the first available given k-sized  window

        for i in range(k):
            if s[i]in vowels:
                curr_vowels+=1

        max_vowels=curr_vowels

        #slide window
        
        for i in range(k,len(s)):
            #add incoming nxt vowel count
            if s[i] in vowels:
                curr_vowels+=1
            #reduce outgoing vowel count
            if s[i-k] in vowels:
                curr_vowels-=1
            
            max_vowels=max(max_vowels,curr_vowels)

            # Small optimization: we can never beat k vowels(since we cant have more elements than k we can make this optimizatiin here)
            if max_vowels == k:
                return k
        return max_vowels