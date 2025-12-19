def merge_the_tools(string, k):
    n = len(string)
    
    # Check if k is a valid factor of n
    if n % k != 0:
        return  # or raise an error if needed
    
    # Split the string into n/k substrings of length k
    for i in range(0, n, k):
        substring = string[i:i+k]
        t = ""
        seen = set()
        
        for char in substring:
            if char not in seen:
                t += char
                seen.add(char)
        
        print(t)

if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)