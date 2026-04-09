class Note:
    def __init__(self, note_value: float, dots: int, bpm: float):
        self.__note_value = note_value
        self.__dots = dots
        self.__bpm = bpm
    
    @property
    def note_value(self):
        return self.__note_value

    @property
    def dots(self):
        return self.__dots
    
    @property
    def bpm(self):
        return self.__bpm

    @note_value.setter
    def note_value(self, note_value: float):
        if (note_value % 2 == 0 or pow(note_value, -1) & 2 == 0 or note_value == 1 and note_value != 0):
            self.__note_value = note_value
        else:
            raise ValueError("Error: note value must be a power of 2 and not 0.")
    
    @dots.setter
    def dots(self, dots: int):
        if (dots >= 0 and is_integer_value(dots)):
            # Checks if the value is a whole number
            self.__dots = dots
        else:
            raise ValueError("Error: numbers of dots must not be negative.")
    
    @bpm.setter
    def bpm(self, bpm: float):
        if (float > 0):
            self.__bpm = bpm
        else:
            raise ValueError("Error: BPM must be greater than 0.")

class TimeSignature:
    def __init__(self, numerator: int, denominator: int):
        self.__numerator = numerator
        self.__denominator = denominator

    @property
    def numerator(self):
        return self.__numerator
    
    @property
    def denominator(self):
        return self.__denominator

    @numerator.setter
    def numerator(self, val: int):
        if (val > 0 and is_integer_value(val)):
            # Check if the given numerator is a whole number greater than 0
            self.__numerator = val
        else:
            raise ValueError("Error: Time signature's numerator must be a whole number of at least 1.")
    
    @denominator.setter
    def denominator(self, val: int):
        if (val == 1 or val % 2 == 0 and is_integer_value(val) and val > 0):
            # Checks if the given denominator is either a 1 or any positive integer that's a multiple of 2
            self.__denominator = val
        else:
            raise ValueError("Error: Time signature's denominator must be at least 1 and is a multiple of 2")

def is_integer_value(val):
    return isinstance(val, int) or isinstance(val, float) and val.is_integer()