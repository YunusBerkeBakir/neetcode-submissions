class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        real_list = strs
        liste= list()

        for i in strs:
            a = [ord(c) for c in i ]
            a.sort()
            b ="".join(chr(c) for c in a)
            liste.append(b)

        gruplar = defaultdict(list)
        for eleman in range(len(liste)):
            gruplar[liste[eleman]].append(real_list[eleman])
        last_list = list(gruplar.values())
        return last_list

            
            