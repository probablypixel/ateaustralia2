# Define input and output file paths
input_file = 'common/landed_titles/00_new_zealand.txt'    # Change this to your actual input file path
output_file = 'output.txt'  # This will be created or overwritten

# Define the prefixes to filter lines
prefixes = ('e_', 'k_', 'd_', 'c_', 'b_')

k_num = 0
d_num = 0
c_num = 0
b_num = 0

# Open the input and output files
with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
    for line in infile:
        stripped_line = line.lstrip()  # Remove leading whitespace
        first_word = stripped_line.split()[0] if stripped_line.split() else ''
        if first_word.startswith(prefixes):
            # if first_word.startswith('e_') and k_num != 0:
            #     outfile.write('county contains: '+ str(b_num) + '\n')
            #     outfile.write('duchy contains: '+ str(c_num+1) + '\n')
            #     outfile.write('kingdom contains: '+ str(d_num+1) + '\n')
            #     outfile.write('empire contains: '+ str(k_num+1) + '\n\n')
            #     k_num = 0
            #     d_num = 0
            #     c_num = 0
            #     b_num = 0
            # if first_word.startswith('k_') and d_num != 0:
            #     outfile.write('county contains: '+ str(b_num) + '\n')
            #     outfile.write('duchy contains: '+ str(c_num+1) + '\n')
            #     outfile.write('kingdom contains: '+ str(d_num+1) + '\n\n')
            #     k_num += 1
            #     d_num = 0
            #     c_num = 0
            #     b_num = 0
            if first_word.startswith(('d_','c_','b_')):
                outword = first_word[2:].replace("nz_", "").replace("_", " ").title()
                outfile.write(' '+first_word + ': "' + outword +'"\n')
                if not first_word.startswith('b_'):
                    outfile.write(' '+first_word + '_adj: "' + outword +'"\n')
            # if first_word.startswith('c_') and b_num != 0:
            #     outfile.write('county contains: '+ str(b_num) + '\n\n')
            #     c_num += 1
            #     b_num = 0
            # if first_word.startswith('b_'):
            #     b_num += 1

            #outfile.write(first_word + '\n')