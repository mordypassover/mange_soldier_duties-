#================================== main =====================================

def menu():
    pass


def get_user_choice_form_menu():
    pass


def loop_program():
    pass


def end_program():
    #prints end
    pass


def main():
    """
    keeps data, calls loop program and end program
    """
    pass


#======================= soldier_manager.py ==================================

def is_soldier_id_in_data(id)-> bool:
    # checks by id is soldier id in data returns bool
    pass



def add_soldier(id, name):
    """
    runs id and name in validation funcs then
    runs is_soldier_id_in_data raises if eny
    return false else adds soldier to data
    """
    pass


def run_add_soldier():
    #gets name and id try running add soldier prints success excepts ValueErrors and prints them
    pass


def remove_soldier(id):
    #runs is id valid and is id in data raises if eny return false else removes soldier from data
    pass


def run_remove_soldier():
    #gets id try remove soldier prints if successful excepts Value errors and prints them
    pass


def show_soldiers()-> list[dict]:
    # returns list of dict id as key and name as value
    pass


#================================ duty_manager.py ===============================

def get_duty():
    pass


def get_day():
    pass


def find_solder(id):
    #validates id and is id in data raises if not valid else returns soldier
    pass


def show_solder_duty():
    #get id try to run find soldier and print except ValueErrors and prints them
    pass


def is_day_valid(day)-> bool:
    #checks if day is weekday
    pass


def is_day_free_for_duty(id, dey, duty)-> bool:
    #runs find soldier checks name and day
    pass


def add_duty(id, dey, duty):
    # runs is day free and is day weekday raises if eny are fals else adds duty
    pass


def run_add_duty():
    #gets id, day, and duty try add duty and print if successful except ValueErrors and print them
    pass

def is_valid_status(status)-> bool:
    #checks if status valid
    pass


def is_duty_in_name(id, duty)-> bool:
    #checks if soldier hase duty
    pass


def update_duty_status(id, duty, status):
    #run is valid id, is duty and is valid status raises if false else changes status
    pass

def run_update_duty_status():
    #gets id duty day try update_duty_status print success except and print exception
    pass


#=================================== utils.py ===================================

def get_id():
    pass


def get_name():
    pass


def is_valid_name(name)-> bool:
    # checks name validation returns bool
    pass


def is_valid_id(id)-> bool:
    #checks id validation returns bool
    pass