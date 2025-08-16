def inc_salary(salary) : return salary + salary * 0.1
lambda salary : salary + salary * 0.1

def inc_all_salary(lst) :
    result = map(lambda salary: salary + salary * 0.1, lst)
    # 또는 result = map(inc_salary, lst)
    return list(result)

salaries = [200000, 2500000, 5000000, 7000000]
increased_salaries = inc_all_salary(salaries)
print(increased_salaries)