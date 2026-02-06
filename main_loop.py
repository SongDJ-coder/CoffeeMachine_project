# TODO .1 :유저가 report를 클릭하면 현 상태의 자원을 보여줌.
# TODO .2 :  유저한테 에스프레소 라떼 카푸치노 중에 뭐 먹을 건지 물어보기
from main import MENU, resources



def machine_report(resourse_state):

        print(f"""
        Water : {resourse_state["water"]}ml
        Milk: {resourse_state["milk"]}ml
        Coffee: {resourse_state["coffee"]}g
        Money: ${resourse_state["money"]}
        """)


def check_money_and_renew(order_input, resourse_state, Meny_dict):
    user_money_total = {
        "quarters": 0,
        "dimes": 0,
        "nickles": 0,
        "pennies": 0
    }
    user_money_total["quarters"] = int(input("quarters"))
    user_money_total["dimes"] = int(input("dimes"))
    user_money_total["nickles"] = int(input("nickles"))
    user_money_total["pennies"] = int(input("pennies"))

    user_change_to_dallor = (user_money_total["quarters"] * 0.25 + user_money_total["dimes"] * 0.10
                             + user_money_total["nickles"] * 0.05 + user_money_total["pennies"] * 0.01)

    if user_change_to_dallor >= Meny_dict[order_input]["cost"]:
        if user_change_to_dallor - Meny_dict[order_input]["cost"] > 0:
            print(user_change_to_dallor)
            print(Meny_dict[order_input]["cost"])
            print("-"*20)
            print(f"Here is your change${user_change_to_dallor - Meny_dict[order_input]["cost"]}")
            # 거스름돈 주기
        print("starting drowing")
        resourse_state["money"] += Meny_dict[order_input]["cost"]
        resourse_state["milk"] -= Meny_dict[order_input]["ingredients"]["milk"]
        resourse_state["water"] -= Meny_dict[order_input]["ingredients"]["water"]
        resourse_state["coffee"] -= Meny_dict[order_input]["ingredients"]["coffee"]
        machine_report(resourse_state)
        # 리포트 갱신 및 출력




    else:
        print("You don't have enough money")
        return


# TODO .3 : 유저가 선택할 경우에 혅재 리소스로 가능한지 홧인하기
# inout_order = input("What do you wat to order? (espresso/latte/cappuccino)"
#                     "if you wnat to see the resource type report:")
#
# TODO .4 : 충분한 양이 있으면 금액을 물어보고 금액 계산에 들어감.
# TODO .5 : 돈 들어가면 금액 계산 들어가서 부족하면 안된다 하거 넘치면 거스름돈을 줌.
def check_resource(order_input, resourse_state,Meny_dict):
    order_input = input("What do you wat to order? (espresso/latte/cappuccino)"
                        "if you wnat to see the resource type report:")

    if order_input == "espresso":
        if (resourse_state["water"] >= Meny_dict[order_input]["ingredients"]["water"] and
                resourse_state["coffee"] >= Meny_dict[order_input]["ingredients"]["coffee"] and
                resourse_state["milk"] >= Meny_dict[order_input]["ingredients"]["milk"]):
            print("You can have it")


            check_money_and_renew(order_input, resourse_state, Meny_dict)

            return resourse_state, True

        else:
            print("Sorry choose another one")

            return resourse_state, True




    elif order_input == "latte":
        if (resourse_state["water"] >= Meny_dict[order_input]["ingredients"]["water"] and
                resourse_state["coffee"] >= Meny_dict[order_input]["ingredients"]["coffee"] and
        resourse_state["milk"] >= Meny_dict[order_input]["ingredients"]["milk"]):
            print("You can have it")

            check_money_and_renew(order_input, resourse_state, Meny_dict)

            return resourse_state, True

        else:
            print("Sorry choose another one")

            return resourse_state, True

    elif order_input == "cappuccino":
        if (resourse_state["water"] >= Meny_dict[order_input]["ingredients"]["water"] and
                resourse_state["coffee"] >= Meny_dict[order_input]["ingredients"]["coffee"] and
                resourse_state["milk"] >= Meny_dict[order_input]["ingredients"]["milk"]):
            print("You can have it")

            check_money_and_renew(order_input, resourse_state, Meny_dict)

            return resourse_state, True
        else:
            print("Sorry choose another one")

            return resourse_state, True

    elif order_input == "report":
        machine_report(resourse_state)

        return resourse_state, True
    else:
        print("Shutting down the coffee machine.")
        return resourse_state, False


#TODO .6 : 구먀할 떄마다 report갱신햐줌.

# TODO .6 : off를 입력하면 장치를 끈다.

machine_resource = resources
machine_menu =MENU

Running = True
input_order = "report"
while Running:
    machine_resource, Running = check_resource(input_order, machine_resource, machine_menu)















