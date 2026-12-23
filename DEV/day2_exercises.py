def count_even(nums):
    # TODO: return how many numbers are even
    count=0
    for n in nums:
        if n%2==0:
            count+=1
    return count

print(count_even([2, 4, 6, 8, 10, 7]))  # expected 5
print(count_even([]))                   # expected 0

def is_palindrome(text):
    # TODO: return True if text reads the same forwards and backwards
    # ignore case: "Madam" should be True
    cleaned=text.lower()
    

    return cleaned==cleaned[::-1]


print(is_palindrome("madam"))   # True
print(is_palindrome("Madam"))   # True
print(is_palindrome("hello"))   # False

def word_count(text):
    # TODO: return dict like {"hello": 2, "world": 1}
    words={}
    for word in text.split():
        if word in words:
            words[word]+=1
        else: 
            words[word]=1
    return words

print(word_count("hello world hello"))

def total_expenses(expenses):
    # expenses = [{"category": "food", "amount": 100}, ...]
    # TODO: return total amount
    amount=0
    for e in expenses:
        amount+=e["amount"]
    return amount

def category_totals(expenses):
    total={}
    for e in expenses:
        total[e["category"]]=total.get(e["category"],0)+e["amount"]
        
    return total

def add_expense(expenses, item, amount, category):
    # your code here
    expenses.append({"item":item,"amount":amount,"category":category})
    return expenses

def filter_by_category(expenses,category):
    result=[]
    for e in expenses:
        if e["category"]==category:
            result.append(e)

    return result

def highest_expense(expenses):
    if not expenses:
        return None
    high=expenses[0]
    for e in expenses:
        if e["amount"]>high["amount"]:
            high=e
    return high

def top_category(expenses):
    if not expenses:
      return None

    top_cat=category_totals(expenses)
    top=0
    for k,v in top_cat.items():
        if v>top:
            top=v
            key=k
    return key




    

data = [
    {"category": "food", "amount": 100},
    {"category": "travel", "amount": 30},
    {"category": "food", "amount": 40},
]

print(total_expenses(data))    # 170
print(category_totals(data)) # {'food': 140, 'travel': 30}
print(add_expense(data, "lunch", 120, "food") ) 
print(filter_by_category(data,"travel"))
print(highest_expense(data))
print(top_category(data))