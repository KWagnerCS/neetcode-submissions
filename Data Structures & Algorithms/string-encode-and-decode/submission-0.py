class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = str(len(strs)).zfill(3)
        for s in strs:
            encoded_string += str(len(s)).zfill(3) + s

        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        stringCount = int(s[:3])
        position = 3
        for i in range(stringCount):
            stringLength = int(s[position:position+3])
            position += 3
            decoded_strs.append(s[position:position+stringLength])
            position += stringLength

        return decoded_strs
