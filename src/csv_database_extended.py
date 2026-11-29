import csv

n=int(input())

f_names=[]
def create_table(order:list):
    with open(f'{order[2]}.csv' , 'w', newline='') as file:
        order = ' '.join(order[3:])
        headger= order[1:-1]
        for f_data in headger.split(','):
            f_names.append(f_data.split()[0])
        writer=csv.writer(file)
        writer.writerow(f_names)

def insert_into(order: list):
    with open(f'{order[2]}.csv', 'a' , newline='') as file:
        order = ' '.join(order[4:])
        row=order[1:-1]
        data=[]
        for field in row.split(','):
            data.append(field)
        data[0]=data[0][1:-1]
        writer = csv.writer(file)
        writer.writerow(data)

            
def result_condition(order:list):
    with open(f'{order[3]}.csv','r',newline='') as file:
        condition = ' '.join(order[5:])

        result_select=[]
        result_select2=[]
        result_select3=[]
        result_second={}
        list_2=[]
        
        dict_csv = csv.DictReader(file)
        if order[1]=='*':
# with '|' :           
            if '|'in condition:
                condition_s=condition.split('|')
                if '>' in condition_s[0]:
                    condition = condition_s[0].split('>')
                    for row in dict_csv:
                        if int(row[condition[0]])> int(condition[1]):
                            result_select.append(row)
                elif '<' in condition_s[0]:
                    condition=condition_s[0].split('<')
                    for row in dict_csv:
                        if int(row[condition[0]])<int(condition[1]):
                            result_select.append(row)
                elif '=' in condition_s[0]:
                    condition=condition_s[0].split('=')
                    for row in dict_csv:
                        if row[condition[0]]==condition[1]:
                            result_select.append(row)
#   comento    
            if '|'in condition:
                condition_s=condition.split('|')
                if '>' in condition_s[1]:
                    condition = condition_s[1].split('>')
                    for row in dict_csv:
                        if int(row[condition[0]])> int(condition[1]):
                            result_select2.append(row)
                elif '<' in condition_s[1]:
                    condition=condition_s[1].split('<')
                    for row in dict_csv:
                        if int(row[condition[0]])<int(condition[1]):
                            result_select2.append(row)
                elif '=' in condition_s[1]:
                    condition=condition_s[1].split('=')
                    for row in dict_csv:
                        if row[condition[0]]==condition[1]:
                            result_select2.append(row)
#   comento
                for i in result_select:
                    result_select3.append(i)
                for i in result_select2:
                    if i not in result_select3:
                        result_select3.append(i)
                print(result_select3)
# with '&' :               
            elif '&'in condition:
                condition_s=condition.split('&')
                if '>' in condition_s[0]:
                    condition = condition_s[0].split('>')
                    for row in dict_csv:
                        if int(row[condition[0]])> int(condition[1]):
                            result_select.append(row)
                elif '<' in condition_s[0]:
                    condition=condition_s[0].split('<')
                    for row in dict_csv:
                        if int(row[condition[0]])<int(condition[1]):
                            result_select.append(row)
                elif '=' in condition_s[0]:
                    condition=condition_s[0].split('=')
                    for row in dict_csv:
                        if row[condition[0]]==condition[1]:
                            result_select.append(row)

                if '>' in condition_s[1]:
                    condition = condition_s[1].split('>')
                    for row in dict_csv:
                        if int(row[condition[0]])> int(condition[1]):
                            result_select2.append(row)
                elif '<' in condition_s[1]:
                    condition=condition_s[1].split('<')
                    for row in dict_csv:
                        if int(row[condition[0]])<int(condition[1]):
                            result_select2.append(row)
                elif '=' in condition_s[1]:
                    condition=condition_s[1].split('=')
                    for row in dict_csv:
                        if row[condition[0]]==condition[1]:
                            result_select2.append(row)
                
                for i in result_select:
                    if i in result_select2:
                        result_select3.append(i)
                print(result_select3)
            else:
                if '>' in condition:
                    condition = condition.split('>')
                    for row in dict_csv:
                        if int(row[condition[0]])> int(condition[1]):
                            result_select.append(row)
                elif '<' in condition:
                    condition=condition.split('<')
                    for row in dict_csv:
                        if int(row[condition[0]])<int(condition[1]):
                            result_select.append(row)
                elif '=' in condition:
                    condition=condition.split('=')
                    for row in dict_csv:
                        if row[condition[0]]==condition[1]:
                            result_select.append(row)
                print(result_select)                    
        else:
            order_2 = order[1][1:-1].split(',')
            if '|'in condition:
                condition_s=condition.split('|')
                if '>' in condition_s[0]:
                    condition = condition_s[0].split('>')
                    for row in dict_csv:
                        for i in order_2:
                            if int(row[condition[0]])> int(condition[1]):
                                result_second[i]=row[i]
                                result_select.append(result_second)
                elif '<' in condition_s[0]:
                    condition=condition_s[0].split('<')
                    for row in dict_csv:
                        for i in order_2:
                            if int(row[condition[0]])<int(condition[1]):
                                result_second[i]=row[i]
                                result_select.append(result_second)
                elif '=' in condition_s[0]:
                    condition=condition_s[0].split('=')
                    for row in dict_csv:
                        for i in order_2:
                            if row[condition[0]]==condition[1]:
                                result_second[i]=row[i]
                                result_select.append(result_second)

                if '>' in condition_s[1]:
                    condition = condition_s[1].split('>')
                    for row in dict_csv:
                        for i in order_2:
                            if int(row[condition[0]])> int(condition[1]):
                                result_second[i]=row[i]
                                result_select2.append(result_second)
                elif '<' in condition_s[1]:
                    condition=condition_s[1].split('<')
                    for row in dict_csv:
                        for i in order_2:
                            if int(row[condition[0]])<int(condition[1]):
                                result_second[i]=row[i]
                                result_select2.append(result_second)
                elif '=' in condition_s[1]:
                    condition=condition_s[1].split('=')
                    for row in dict_csv:
                        for i in order_2:
                            if row[condition[0]]==condition[1]:
                                result_second[i]=row[i]
                                result_select2.append(result_second)
                for i in result_select:
                    result_select3.append(i)
                for i in result_select2:
                    if i not in result_select3:
                        result_select3.append(i)
                print(result_select3)
                     
            elif '&'in condition:
                condition_s=condition.split('&')
                if '>' in condition_s[0]:
                    condition = condition_s[0].split('>')
                    for row in dict_csv:
                        for i in order_2:
                            if int(row[condition[0]])> int(condition[1]):
                                result_second[i]=row[i]
                                result_select.append(result_second)
                elif '<' in condition_s[0]:
                    condition=condition_s[0].split('<')
                    for row in dict_csv:
                        for i in order_2:
                            if int(row[condition[0]])<int(condition[1]):
                                result_second[i]=row[i]
                                result_select.append(result_second)
                elif '=' in condition_s[0]:
                    condition=condition_s[0].split('=')
                    for row in dict_csv:
                        for i in order_2:
                            if row[condition[0]]==condition[1]:
                                result_second[i]=row[i]
                                result_select.append(result_second)
                if '>' in condition_s[1]:
                    condition = condition_s[1].split('>')
                    for row in dict_csv:
                        for i in order_2:
                            if int(row[condition[0]])> int(condition[1]):
                                result_second[i]=row[i]
                                result_select2.append(result_second)
                elif '<' in condition_s[1]:
                    condition=condition_s[1].split('<')
                    for row in dict_csv:
                        for i in order_2:
                            if int(row[condition[0]])<int(condition[1]):
                                result_second[i]=row[i]
                                result_select2.append(result_second)
                elif '=' in condition_s[1]:
                    condition=condition_s[1].split('=')
                    for row in dict_csv:
                        for i in order_2:
                            if row[condition[0]]==condition[1]:
                                result_second[i]=row[i]
                                result_select2.append(result_second)
                for i in result_select:
                    if i  in result_select2:
                        result_select3.append(i)
                print(result_select3)  
            else:
                if '>' in condition:
                    condition = condition.split('>')
                    for row in dict_csv:
                        for i in order_2:
                            if int(row[condition[0]])> int(condition[1]):
                                result_second[i]=row[i]
                                result_select.append(result_second)
                elif '<' in condition:
                    condition=condition.split('<')
                    for row in dict_csv:
                        for i in order_2:
                            if int(row[condition[0]])<int(condition[1]):
                                result_second[i]=row[i]
                                result_select.append(result_second)
                elif '=' in condition:
                    condition=condition.split('=')
                    for row in dict_csv:
                        for i in order_2:
                            if row[condition[0]]==condition[1]:
                                result_second[i]=row[i]
                                result_select.append(result_second)
                for i in result_select:
                    if i not in list_2:
                        list_2.append(i)
                print(list_2)  

def main():
    order=input().split()
    if order[0]=='CREATE' and order[1]=='TABLE':
        create_table(order)
    elif order[0]=='INSERT' and order[1]=='INTO' and order[3]=='VALUES':
        insert_into(order)
    elif order[0]=='SELECT' and order[2]=='FROM'and order[4]=='WHERE':
        result_condition(order)
    else:
        print('order is not right!!')

while n!=0:
    main()
    n-=1