class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_str = re.sub(r'[^A-Za-z0-9]', '', s)
        rev_str = clean_str[::-1]
        return clean_str.lower() == rev_str.lower()