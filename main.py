import sys
import argparse

commands = {
    'LOAD': {'opcode': 5, 'args': ['const', 'addr_dest'], 'size': 8},
    'READ': {'opcode': 11, 'args': ['addr_src', 'addr_dest'], 'size': 9},
    'WRITE': {'opcode': 19, 'args': ['offset', 'addr_src', 'addr_base'], 'size': 11},
    'SGN': {'opcode': 13, 'args': ['addr_src', 'addr_dest'], 'size': 9}
}

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('input')
    parser.add_argument('--output', action='store_true')
    parser.add_argument('--test', action='store_true')
    return parser.parse_args()

def parse_line(line):
    line = line.split(';')[0].strip()
    if not line:
        return None
    parts = line.split()
    mnemonic = parts[0].upper()
    args = [int(x.strip(',')) for x in parts[1:]]
    return mnemonic, args

def translate_to_ir(mnemonic, args):
    cmd_spec = commands[mnemonic]
    return {
        'opcode': cmd_spec['opcode'],
        'args': dict(zip(cmd_spec['args'], args)),
        'size': cmd_spec['size']
    }

def format_ir_for_test(ir_cmd):
    opcode = ir_cmd['opcode']
    args = ir_cmd['args']
    
    if opcode == 5:
        return f"Код команды = {opcode}, Аргумент B = {args['const']}, Аргумент C = {args['addr_dest']}"
    elif opcode == 11:
        return f"Код команды = {opcode}, Аргумент B = {args['addr_src']}, Аргумент C = {args['addr_dest']}"
    elif opcode == 19:
        return f"Код команды = {opcode}, Аргумент B = {args['offset']}, Аргумент C = {args['addr_src']}, Аргумент D = {args['addr_base']}"
    elif opcode == 13:
        return f"Код команды = {opcode}, Аргумент B = {args['addr_src']}, Аргумент C = {args['addr_dest']}"

def verify_test_results(ir_program):
    expected_results = [
        {'opcode': 5, 'args': {'const': 541, 'addr_dest': 239}},
        {'opcode': 11, 'args': {'addr_src': 581, 'addr_dest': 359}},
        {'opcode': 19, 'args': {'offset': 920, 'addr_src': 846, 'addr_base': 362}},
        {'opcode': 13, 'args': {'addr_src': 426, 'addr_dest': 649}}
    ]
    flag = True
    
    for i, (actual, expected) in enumerate(zip(ir_program, expected_results)):
        opcode_match = actual['opcode'] == expected['opcode']
        args_match = actual['args'] == expected['args']
        
        print(f"Команда №{i+1}:\n")
        print(f"Ожидалось: Код команды = {expected['opcode']}, {', '.join(f'{k}={v}' for k, v in expected['args'].items())}")
        print(f"Получено:  Код команды = {actual['opcode']}, {', '.join(f'{k}={v}' for k, v in actual['args'].items())}\n")
        
        if not (opcode_match and args_match):
            flag = False
    
    if flag:
        print("\nТест пройдены")
    else:
        print("\nТесты не пройдены")
    
    return flag

def main():
    args = parse_args()
    ir_program = []

    with open(args.input, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            parsed = parse_line(line)
            if parsed:
                mnemonic, operands = parsed
                ir_cmd = translate_to_ir(mnemonic, operands)
                ir_program.append(ir_cmd)

    if args.test:
        verify_test_results(ir_program)
            
    if args.output:
        print("Внутреннее представление программы:")
        for i, cmd in enumerate(ir_program):
            print(f"Команда {i+1}: {format_ir_for_test(cmd)}")

if __name__ == '__main__':
    main()