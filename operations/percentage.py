def percentage(a, b):
    # a, b'nin yuzde kacidir
    try: # Attmepts to parse given arguments a and b to floats for arithmitc operations 
        a = float(a)
        b = float(b)
        return (a / b) * 100
    except: # Returns error if arguemtns given cannot be parsed
        return "Error"
    
