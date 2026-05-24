import utils


def add_duty_to_soldier(soldier_id: int, duty_name: str, day: str, soldiers_list) -> None:
    """
    מוסיפה תורנות חדשה לחייל.

    סוג: לוגיקה עסקית (Business Logic)

    מקבלת:
        soldier_id (int): מספר אישי של החייל
        duty_name (str): שם התורנות
        day (str): יום בשבוע (sunday/monday/tuesday/wednesday/thursday)

    מחזירה:
        None - הפונקציה מוסיפה את התורנות או זורקת exception

    זורקת:
        KeyError: אם חייל עם id זה לא נמצא במערכת
        ValueError: אם תורנות עם שם זה כבר קיימת לחייל
        ValueError: אם day לא חוקי (friday/saturday או ערך לא תקין)

    למה הפונקציה קיימת:
    לוגיקה עסקית של הוספת תורנות.
    מבצעת בדיקות ומוסיפה תורנות לחייל.
    זורקת exceptions במקרה של שגיאה במקום להחזיר False.
    """
    if not utils.is_valid_day(day):
        raise ValueError("not valid day")

    soldier = utils.find_soldier_by_id(soldier_id,soldiers_list)
    if soldier is None:
        raise KeyError(f"soldier id - {soldier_id} not found")

    for duty in soldier["duties"]:
        if duty["name"] == duty_name:
            raise ValueError("duty already exists")
    soldier["duties"].append({"name": duty_name, "day": day, "status": "pending"
})



def update_duty_status(soldier_id: int, duty_name: str, new_status: str, soldier_list) -> None:
    """
    מעדכנת את הסטטוס של תורנות.

    סוג: לוגיקה עסקית (Business Logic)

    מקבלת:
        soldier_id (int): מספר אישי של החייל
        duty_name (str): שם התורנות
        new_status (str): סטטוס חדש (pending/completed/missed)

    מחזירה:
        None - הפונקציה מעדכנת את הסטטוס או זורקת exception

    זורקת:
        KeyError: אם חייל עם id זה לא נמצא במערכת
        KeyError: אם תורנות עם שם זה לא נמצאה לחייל
        ValueError: אם new_status לא חוקי (לא pending/completed/missed)

    למה הפונקציה קיימת:
    לוגיקה עסקית של עדכון סטטוס.
    מבצעת בדיקות ומעדכנת את הסטטוס.
    זורקת exceptions במקרה של שגיאה במקום להחזיר False.
    """

    soldier = utils.find_soldier_by_id(soldier_id, soldier_list)

    if not utils.is_valid_status(new_status):
        raise ValueError("not valid duty status")

    if not soldier:
        raise KeyError("soldier not found")

    duties = soldier["duties"]
    for duty in duties:
            if duty["name"] == duty_name:
                duty["status"] = new_status
                return

    raise KeyError("duty not found")


def get_soldier_duties(soldier_id: int, soldier_list) -> list:
    """
    מחזירה את רשימת התורנויות של חייל.

    סוג: גישה לנתונים (Data Access)

    מקבלת:
        soldier_id (int): מספר אישי של החייל

    מחזירה:
        list: רשימת תורנויות (מילונים)
              רשימה ריקה אם אין תורנויות

    זורקת:
        KeyError: אם חייל עם id זה לא נמצא במערכת

    למה הפונקציה קיימת:
    גישה מבוקרת לתורנויות של חייל.
    מפרידה בין הנתונים לבין הגישה אליהם.
    זורקת exception אם החייל לא קיים (במקום להחזיר רשימה ריקה).
    """

    soldier = utils.find_soldier_by_id(soldier_id, soldier_list)
    if not soldier :
        raise KeyError("soldier not found")

    return soldier["duties"]


