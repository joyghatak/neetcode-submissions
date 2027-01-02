class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []

        for s in strs:
            encoded.append(str(len(s)) + "#" + s)

        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):

            j = s.index("#", i)

            length = int(s[i:j])

            start = j + 1
            end = start + length

            result.append(s[start:end])

            i = end

        return result

