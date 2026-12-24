class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_strs = ""
        for string in strs:
            encoded_strs += str(len(string)) + '#' + string
        return encoded_strs

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        j = 0

        while i < len(s):
            j = i
            while s[j].isdigit():
                j += 1
            length = int(s[i:j])
            word_start = j + 1
            word_end = word_start + length
            word = s[word_start:word_end]

            decoded_strs.append(word)
            i = word_end
        return decoded_strs    

