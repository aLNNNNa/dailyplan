def get_input(prompt):
    value = input(prompt).strip()

    if value.lower() == "q":
        return None

    return value


def get_positive_integer(prompt):
    while True:
        value = get_input(prompt)

        if value is None:
            return None

        try:
            number = int(value)

            if number > 0:
                return number
            else:
                print("次数必须为正整数！")

        except ValueError:
            print("请输入整数！")


def format_time(prompt):
    while True:
        time = get_input(prompt)

        if time is None:
            return None

        time = time.replace("：", ":")

        try:
            if ":" not in time:
                time = f"{int(time):02d}:00"

            hour, minute = time.split(":")
            hour = int(hour)
            minute = int(minute)

            if 0 <= hour <= 23 and 0 <= minute <= 59:
                return f"{hour:02d}:{minute:02d}"
            else:
                print("数字不符合范围，重新输入！")

        except ValueError:
            print("请输入正确的时间格式！")