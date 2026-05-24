#git_repo - https://github.com/mordypassover/mange_soldier_duties-.git

import soldier_manager
import duty_manager


def show_menu() -> None:
    """
    מציגה את התפריט הראשי למשתמש.

    מקבלת: כלום
    מחזירה: כלום (מדפיסה לקונסול)

    למה הפונקציה קיימת:
    הפרדה בין הצגת התפריט לבין הלוגיקה העסקית.
    אם נרצה לשנות את התצוגה, נשנה רק כאן.
    """
    print(
          "to add soldier enter 1\n"
          "to remove soldier enter 2\n"
          "to view soldiers list enter 3\n"
          "to add duty enter 4\n"
          "to update soldier status enter 5\n"
          "to view soldier duty and status 6\n"
          "to exit enter 7 \n")


def get_user_choice() -> str:
    """
    מקבלת בחירה מהמשתמש.

    מקבלת: כלום
    מחזירה: מחרוזת המייצגת את בחירת המשתמש

    למה הפונקציה קיימת:
    הפרדת קבלת קלט מהמשתמש מהלוגיקה של עיבוד הבחירה.
    מאפשר להחליף את שיטת הקלט בעתיד (למשל, GUI).
    raises ValueError if input not valid
    """
    user_input=input("please enter your choice: ")
    if user_input not in '1234567' :
        raise ValueError("input not valid")
    return user_input


def handle_user_choice() -> str | None:
    """
    returns user input if valid else None
    """
    try:
        return get_user_choice()
    except ValueError as a:
        print(a)


def handle_add_soldier(soldiers_list) -> None:
    """
    מטפלת בתהליך הוספת חייל חדש.
    מקבלת קלט מהמשתמש וקוראת לפונקציות המתאימות.

    מקבלת: כלום
    מחזירה: כלום

    למה הפונקציה קיימת:
    מפרידה בין הקלט/פלט לבין הלוגיקה העסקית.
    main.py אחראי על אינטראקציה עם המשתמש,
    soldier_manager.py אחראי על הלוגיקה.
    """
    new_id = int(input("enter new id: "))
    name = input("enter soldiers name: ")
    try:
        soldier_manager.add_soldier(new_id, name, soldiers_list)
    except ValueError as a:
        print(a)


def handle_remove_soldier(soldiers_list) -> None:
    """
    מטפלת בתהליך הסרת חייל.
    מקבלת קלט מהמשתמש וקוראת לפונקציות המתאימות.

    מקבלת: כלום
    מחזירה: כלום

    למה הפונקציה קיימת:
    הפרדה בין UI לבין לוגיקה עסקית.
    """
    remove_id = int(input("enter id to remove: "))
    try:
        soldier_manager.remove_soldier(remove_id,soldiers_list)
    except KeyError as a:
        print(a)


def handle_view_soldiers(soldiers_list) -> None:
    """
    מטפלת בתהליך הצגת כל החיילים.
    קוראת לפונקציה המתאימה ומציגה את התוצאה.

    מקבלת: כלום
    מחזירה: כלום

    למה הפונקציה קיימת:
    הפרדה בין קבלת הנתונים לבין הצגתם.
    """
    print(soldier_manager.get_all_soldiers(soldiers_list))


def handle_add_duty(soldiers_list) -> None:
    """
    מטפלת בתהליך הוספת תורנות לחייל.
    מקבלת קלט מהמשתמש וקוראת לפונקציות המתאימות.

    מקבלת: כלום
    מחזירה: כלום

    למה הפונקציה קיימת:
    הפרדה בין UI לבין לוגיקה עסקית.
    """
    soldier_id = int(input("enter wanted id: "))
    duty_name = input("enter duty: ")
    day =  input("enter day: ")
    try:
        duty_manager.add_duty_to_soldier(soldier_id, duty_name, day, soldiers_list)
    except (ValueError, KeyError) as a:
        print(a)


def handle_update_duty_status(soldiers_list) -> None:
    """
    מטפלת בתהליך עדכון סטטוס תורנות.
    מקבלת קלט מהמשתמש וקוראת לפונקציות המתאימות.

    מקבלת: כלום
    מחזירה: כלום

    למה הפונקציה קיימת:
    הפרדה בין UI לבין לוגיקה עסקית.
    """
    soldier_id = int(input("enter wanted id: "))
    duty_name = input("enter duty: ")
    new_status = input("enter new status: ")
    try:
        duty_manager.update_duty_status(soldier_id, duty_name, new_status, soldiers_list)
    except  (ValueError, KeyError) as a:
        print(a)


def handle_view_soldier_duties(soldiers_list) -> None:
    """
    מטפלת בתהליך הצגת תורנויות של חייל.
    מקבלת קלט מהמשתמש וקוראת לפונקציות המתאימות.

    מקבלת: כלום
    מחזירה: כלום

    למה הפונקציה קיימת:
    הפרדה בין UI לבין לוגיקה עסקית.
    """
    soldier_id = int(input("enter wanted id: "))
    try:
        print(duty_manager.get_soldier_duties(soldier_id, soldiers_list))
    except KeyError as a:
        print(a)


def handel_routing(choice, soldiers_list) -> bool:
    # routs to wanted func
    if choice == '1':
        handle_add_soldier(soldiers_list)
    elif choice == '2':
        handle_remove_soldier(soldiers_list)
    elif choice == '3':
        handle_view_soldiers(soldiers_list)
    elif choice == '4':
        handle_add_duty(soldiers_list)
    elif choice == '5':
        handle_update_duty_status(soldiers_list)
    elif choice == '6':
        handle_view_soldier_duties(soldiers_list)
    elif choice == '7' :
        return False
    return True


def main() -> None:
    """
    הפונקציה הראשית של התוכנית.
    מריצה לולאה ראשית שמציגה תפריט, מקבלת בחירה ומפעילה פעולה.

    מקבלת: כלום
    מחזירה: כלום

    למה הפונקציה קיימת:
    נקודת הכניסה לתוכנית. מנהלת את הזרימה הראשית.
    """

    soldiers_list=[]

    run_flag = True

    while run_flag:
        show_menu()
        user_choice = handle_user_choice()
        run_flag = handel_routing(user_choice, soldiers_list)


if __name__ == "__main__":
    main()