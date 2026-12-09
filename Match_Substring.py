class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """

        replace = {}

        for a, b in mappings:
            if a not in replace:
                replace[a] = set()
            replace[a].add(b)

        for i in range(len(s) - len(sub) + 1):
            match = True

            for j in range(len(sub)):
                if s[i + j] != sub[j]:
                    if sub[j] not in replace or s[i + j] not in replace[sub[j]]:
                        match = False
                        break

            if match:
                return True

        return False
