class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        sentence = 0

        for i in range(len(sentences)):
            if len(sentences[i].split()) > sentence:
                sentence = len(sentences[i].split())

        return sentence
