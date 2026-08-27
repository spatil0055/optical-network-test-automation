class BERAnalyzer:
    @staticmethod
    def calculate(bit_errors,total_bits):
        if total_bits<=0: raise ValueError("total_bits must be > 0")
        return bit_errors/total_bits
    @staticmethod
    def validate(result,maximum_ber): return result.ber<=maximum_ber
