

import ast
import code
#tier one: simple syntax error detection
#maps syntax error types to friendly messages
ERROR_HINTS = {
    "SyntaxError": "It looks like there is a grammar mistake in your code. Did you forget a punctuation mark?",
    "IndentationError": "Python relies on consistent spacing (indentation). Check that your code blocks line up correctly.",
    "TabError": "It looks like you mixed tabs and spaces. Try converting them all to spaces.",
    "EOFError": "Unexpected End of File. Did you forget to close a parenthesis ')' or a block?",
    "EOLError": "EOL (End of Line) Error. Did you forget to close a string with a quote mark?"
}

def check_syntax(code_string):
    """
    Parses code to find syntax errors.
    Returns: (is_valid, feedback_message)
    """
    try:
        # Attempt to parse the code into an AST
        ast.parse(code_string)
        return True, None  # No syntax errors found!

    except SyntaxError as e:
        # If a syntax error occurs, catch it here
        error_type = type(e).__name__
        line_num = e.lineno
        msg = e.msg # Get the specific message from Python
        
        # Check for specific edge cases like "EOL" which show up as SyntaxError usually
        if "EOL" in msg:
             friendly_hint = ERROR_HINTS["EOLError"]
        elif "unexpected EOF" in msg:
             friendly_hint = ERROR_HINTS["EOFError"]
        else:
             # Get the friendly hint (or a default message)
             friendly_hint = ERROR_HINTS.get(error_type, "Something is wrong with the syntax here.")
        
        # Construct the feedback
        feedback = f"Tier 1 (Syntax): On line {line_num}: {friendly_hint}"
        
        return False, feedback
    
    except Exception as e:
        # Catch-all for any other weird parsing errors
        return False, f"Tier 1 (Syntax): An unexpected error occurred: {str(e)}"
