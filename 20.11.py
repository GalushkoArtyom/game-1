import re
#
# def count_word_in_file(path, word):
#     with open ("file.txt", 'r') as f:
#         lines = f.readlines()
#         for i in lines:
#             counter=0
#             if i == 'word':
#                 counter+=1
#                 print(counter)
#

# def copy_file(path):
#     # with open(path, 'r') as f:
#         text=f.read()
#         index = path.rfind('.')
#         new_path = path[:index]+'(copy).txt'
#     with open (new_path, 'w') as file:
#         file.write(text)
#
# copy_file('file.txt')

vocab = ('гавно', 'жопа', 'урод')
def remove_words(path):
    with open(path, 'r+') as file:
        text = file.read()
        result_list = re.split(r'[\s\n]',text)
        for i in result_list:
            if i in vocab:
                result_list.remove(i)
        print(str(result_list))
        file.seek(0)
        file.write(result_list)
свыявфывф
