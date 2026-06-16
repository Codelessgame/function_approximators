
# how to approximate a function

#1. first have a loss function - (distance function)

#it cannot have negative value
    #1.1 least squares 
    #1.2 fourier transforms
    #1.3 lagrange interpolation

#how to change the prediciton based on the loss function
#if there is a periodic 
import numpy as np
import random
import operator

import math
import random


def generate_complex_math_function(n_varibles, d):
    # Unary operations (1 input)
    unary_ops = {
        'sin': lambda x: math.sin(x),
        'log': lambda x: math.log(abs(x) + 1e-9), # Ensure x > 0
    }
    
    # Binary operations (2 inputs)
    binary_ops = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '**': lambda a, b: pow(min(abs(a), 10), min(abs(b), 3)) # Constrain to prevent Overflow
    }
    
    all_op_types = ['unary', 'binary']

    def build(remaining_ops):
        if remaining_ops <= 0:
            # Base case: Return a variable or a variable minus a constant
            idx = random.randint(0, n_varibles - 1)
            const = round(random.uniform(1, 10), 2)
            # Incorporating your (x - some_number) requirement
            return (lambda *args: args[idx] - const), f"(x{idx} - {const})"

        # Randomly choose between a unary or binary operation
        op_type = random.choice(all_op_types)
        
        if op_type == 'unary' or remaining_ops == 1:
            op_name = random.choice(list(unary_ops.keys()))
            inner_fn, inner_str = build(remaining_ops - 1)
            
            return (lambda *args: unary_ops[op_name](inner_fn(*args)), 
                    f"{op_name}({inner_str})")
        
        else: # Binary operation
            op_name = random.choice(list(binary_ops.keys()))
            # Split remaining complexity between two branches
            left_d = random.randint(0, remaining_ops - 1)
            right_d = (remaining_ops - 1) - left_d
            
            left_fn, left_str = build(left_d)
            right_fn, right_str = build(right_d)
            
            return (lambda *args: binary_ops[op_name](left_fn(*args), right_fn(*args)), 
                    f"({left_str} {op_name} {right_str})")

    func, expression_str = build(d)
    return func, expression_str



def function_sampler(func, n_inputs, num_samples=10, input_range=(-10, 10)):
    """
    Samples the generated function over a random distribution of inputs.
    
    Args:
        func: The lambda/function to test.
        n_inputs: Number of input variables (x0, x1...).
        num_samples: How many points to sample.
        input_range: Tuple of (min, max) for random input generation.
    """
    # Generate random test points: shape (num_samples, n_inputs)
    samples = np.random.uniform(input_range[0], input_range[1], size=(num_samples, n_inputs))
    
    results = []
    for s in samples:
        try:
            # We unpack the row 's' into the function arguments
            res = func(*s)
            results.append(res)
        except (ValueError, OverflowError, ZeroDivisionError):
            results.append(None) # Catch math errors gracefully
            
    return samples, results


def neural_network_approximator():
    pass

def symbolic_regression_aproximator():
    pass













    







