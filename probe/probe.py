import sys,json; sys.path.insert(0,'probe/t/tools'); import office_lists as O
for k in('ioi','ganhri','sai','idea'): O.LISTS.pop(k)
O.main('probe/t/office_lists.json'); print(len(json.load(open('probe/t/office_lists.json'))['rows']))
