class Solution:
    def reverseBits(self, n: int) -> int:
        bit = bin(n)[2:]      # Remove '0b'
        bit = bit.zfill(32)   # Make it 32 bits

        reverse = bit[::-1]   # Reverse the bits

        return int(reverse, 2)  # Convert binary string to integer