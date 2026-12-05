class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        index = 0
        curr_wave = []
        result = ""
        while True:
            for string in strs:
                if index > len(string)-1:
                    return result
                curr_wave.append(string[index])
            prev = curr_wave[0]
            for char in curr_wave:
                if not char == prev:
                    return result
                prev = char
            result += prev
            index += 1
            curr_wave = []