import os
import sys


left_paren = '('
right_paren = ')'
or_oper = 'or'
and_opr = 'and'
not_opr = 'not'
def parse_q(value):
        if value.startswith(left_paren):
            parem_count = 1
            for i,c in enumerate(value[1:]):
                i += 1
                if c == left_paren:
                    parem_count += 1
                elif c == right_paren:
                    parem_count -= 1
                else:
                    pass
                if parem_count == 0:
                    _value = value[1:i]
                    _value = _value.strip()
                    _rem_value = value[i:]
                    _rem_value = _rem_value.strip()
                    result = None
                    if _rem_value.startswith(or_oper):
                        _rem_value = _rem_value.removeprefix(or_oper)
                        result = parse_q(value) | parse_q(_rem_value)
                    elif _rem_value.startswith(and_opr):
                        _rem_value = removeprefix.removeprefix(and_opr)
                        result = parse_q(value) & parse_q(_rem_value)
                return result
        elif value.startswith(not_opr):
            _value = value.split(or_oper).split(and_opr)[0]
            _index = len(_value)
            _value = _value[len(not_opr):]
            _value = _value.strip()
            _field,_value = _value.split('=')
            result = ~Q(**{_field:_value})
            _rem_value = value[_index:]
            _rem_value = _rem_value.strip()
            if _rem_value.startswith(or_oper):
                _rem_value = _rem_value.removeprefix(or_oper)
                result = result | parse_q(_rem_value)
            elif _rem_value.startswith(and_opr):
                _rem_value = removeprefix.removeprefix(and_opr)
                result = result & parse_q(_rem_value)
            return result
        else:
            _value = value.split(or_oper).split(and_opr)[0]
            _index = len(_value)
            _value = _value.strip()
            _field,_value = _value.split('=')
            _field = _field.strip()
            _value = _value.strip()
            result = Q(**{_field:_value})
            _rem_value = value[_index:]
            _rem_value = _rem_value.strip()
            if _rem_value.startswith(or_oper):
                _rem_value = _rem_value.removeprefix(or_oper)
                result = result | parse_q(_rem_value)
            elif _rem_value.startswith(and_opr):
                _rem_value = removeprefix.removeprefix(and_opr)
                result = result & parse_q(_rem_value)
            else:
                pass
            return result



                
