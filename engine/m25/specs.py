import sys
sys.path.insert(0, "/home/claude/facts/m25")
from mt import *

def ann(p, r, y): return p * ((1 + r) ** y - 1) / r if y > 0 else 0
def mon(p, ar, y): r = ar / 12; return p * ((1 + r) ** (y * 12) - 1) / r if y > 0 else 0
E = [0.25, 0.2, 0.2, 0.5, 0.45]

SP = {
 "latte": ("Your coffee costs $172,000", [
    TX("THE REAL COST OF COFFEE", "$172,391", "cup", RED, 1.0),
    TC("PER YEAR", 0, 1825, "$", "small"),
    TG("+7% A YEAR", "small"),
    TA("INVESTED", lambda y: ann(1825, .07, y), 30, "$172,391", lab_done="AFTER 30 YEARS"),
    TB([("SPENT", 54750, WH), ("INVESTED", 172391, GR)], "3×")], E),
 "weight": ("What a million dollars weighs", [
    TX("$1,000,000 IN $1 BILLS", "≈ 1 TON", "scale", GR),
    TX("ONE BILL", "≈ 1 GRAM", None, WH, sub="1,000,000 BILLS = 1,000 KG"),
    TC("$1,000,000 IN $100 BILLS", 0, 10, "{:.0f} KG", "small", WH, GR),
    TS("$1 BILLION?", GR),
    TX("$1 BILLION IN $100 BILLS", "≈ 10 TONS", "elephants", GR, 0.8)], [0.25, 0.2, 0.25, 0.9, 0.45]),
 "tenk": ("$10,000 left for 50 years", [
    TX("$10,000 → 50 YEARS", "$1,173,909", "small", GR),
    TG("+10% A YEAR", "small"),
    TC("AFTER 10 YEARS", 10000, 25937, "$", "small"),
    TC("AFTER 30 YEARS", 25937, 174494, "$", "stack"),
    TA("INVESTED", lambda y: 10000 * 1.1 ** y, 50, "$1.17 MILLION", lab_done="AFTER 50 YEARS", ylab="YEAR")], E),
 "fivehundred": ("$500 a month to millions", [
    TX("$500 A MONTH", "→ $1,745,504", "stack", GR),
    TG("AGE 20 · +8% A YEAR", "person"),
    TC("BY AGE 40", 0, mon(500, .08, 20), "$", "stack"),
    TA("INVESTED", lambda y: mon(500, .08, y), 40, "$1.7 MILLION", lab_done="BY AGE 60", age=True),
    TB([("YOU PUT IN", 240000, WH), ("YOU HAVE", 1745504, GR)], "7×")], E),
 "phone": ("What your phone really costs", [
    TX("YOUR NEW PHONE", "= 60 HOURS", "phone", RED),
    TX("YOU EARN", "$20 / HOUR", "person", WH),
    TC("HOURS OF WORK", 0, 60, "{:.0f} HOURS", "clock", WH, RED, "BEFORE TAXES"),
    TT([("1.5", "WEEKS FULL-TIME", RED), ("60", "HOURS", WH)]),
    TX("", "", "phone", WH, 1.2, at=0.2, slam_txt="FOR ONE PHONE", slamcol=RED)], E),
 "subs": ("Your subscriptions cost $131,000", [
    TX("$50 / MONTH IN SUBSCRIPTIONS", "$131,241", "phone", RED),
    TC("PER YEAR", 0, 600, "$", "small"),
    TC("OVER 40 YEARS", 0, 24000, "$", "stack", WH, RED),
    TG("INVESTED AT 7%?", "stack"),
    TA("INVESTED", lambda y: mon(50, .07, y), 40, "$131,241", lab_done="AFTER 40 YEARS")], E),
 "bracket": ("The tax bracket myth", [
    TX("HIGHER TAX BRACKET", "= POORER?", "person", RED),
    TT([("20%", "UP TO $50,000", WH), ("30%", "ABOVE $50,000", RED)]),
    TX("YOU EARN", "$51,000", "stack", WH),
    TB([("TAXED AT 20%", 50000, WH), ("TAXED AT 30%", 1000, RED)]),
    TX("THE TRUTH", "MORE MONEY", "rain", GR, at=1.2, slam_txt="ALWAYS MORE", slamcol=GR)], E),
 "yearone": ("$1 invested in year 1", [
    TX("$1 INVESTED IN YEAR 1", "AT 5% A YEAR", "small", WH),
    TC("AFTER 100 YEARS", 1, 131.5, "$", "small"),
    TC("AFTER 1,000 YEARS", 131.5, 1.5e21, lambda v: "${:.1e}".format(v).replace("e+", " × 10^"), "stack", WH, GR, None, 0.08),
    TX("TODAY", "43 DIGITS", "tower", GR, at=1.4, slam_txt="$8 × 10^42", slamcol=GR),
    TS("TIME WINS", GR)], [0.25, 0.2, 0.3, 0.5, 0.7]),
 "kid": ("$100 a month makes your kid a millionaire", [
    TX("$100 / MONTH UNTIL 18", "→ MILLIONAIRE", "small", GR),
    TC("TOTAL PUT IN", 0, 21600, "$", "small"),
    TA("INVESTED", lambda y: mon(100, .07, y), 18, "$43,072", lab_done="AT 18", age=False, ylab="AGE"),
    TX("THEN", "STOP ADDING", "small", WH),
    TA("NO MORE DEPOSITS", lambda y: mon(100, .07, 18) * 1.07 ** (y - 18) if y > 18 else mon(100, .07, 18), 65, "$1,035,699", lab_done="AT 65", ylab="AGE")], E),
 "onepercent": ("1% better every day", [
    TX("1% BETTER EVERY DAY", "= 37× BETTER", "small", GR),
    TX("THE MATH", "1.01 ^ 365", None, WH),
    TC("RESULT", 1, 37.8, "{:.1f}×", "tower", WH, GR, "37.8×", 2.0),
    TS("1% WORSE?", RED),
    TC("1% WORSE EVERY DAY", 1, 0.03, "{:.2f}×", None, WH, RED, "≈ 0")], [0.25, 0.2, 0.45, 0.8, 0.5]),
 "carpay": ("Your car payment could make you a millionaire", [
    TX("YOUR CAR PAYMENT", "= $1.3 MILLION?", "car", GR),
    TF("EVERY MONTH", "$500", "car"),
    TG("INVEST IT AT 7%", "stack"),
    TA("INVESTED", lambda y: mon(500, .07, y), 40, "$1.3 MILLION", lab_done="AFTER 40 YEARS"),
    TB([("CAR PAYMENTS", 240000, RED), ("INVESTED", 1312407, GR)])], E),
 "gold": ("All the gold ever mined", [
    TX("ALL GOLD EVER MINED", "= 1 CUBE", "gold", "#FFD978", 0.9),
    TC("TONS OF GOLD", 0, 222600, "n", "gold", WH, "#FFD978"),
    TC("EACH SIDE", 0, 22, "{:.0f} METERS", "gold", WH, "#FFD978", "22 METERS"),
    TX("ABOUT AS TALL AS", "7 FLOORS", "gold", "#FFD978", 0.9),
    TX("ALL OF IT", "1 BLOCK", "gold", "#FFD978", 1.0)], E),
 "credit": ("How $1,000 of debt becomes $10,000", [
    TX("$1,000 CARD DEBT", "→ $10,765", "card", RED),
    TT([("24%", "PER YEAR", RED), ("2%", "EVERY MONTH", RED)]),
    TX("PAY NOTHING", "INTEREST ON INTEREST", "card", RED),
    TC("AFTER 5 YEARS", 1000, 3281, "$", "stack", WH, RED),
    TC("AFTER 10 YEARS", 3281, 10765, "$", "tower", WH, RED, "$10,765", 1.5)], E),
 "dollarday": ("$1 a day from birth", [
    TX("$1 A DAY FROM BIRTH", "→ MILLIONAIRE", "small", GR),
    TC("PER YEAR", 0, 365, "$", "small"),
    TA("INVESTED", lambda y: ann(365, .07, y), 40, None, lab_done="BY AGE 40", ylab="AGE"),
    TA("INVESTED", lambda y: ann(365, .07, y), 80, "$1.16 MILLION", lab_done="BY AGE 80", ylab="AGE"),
    TX("", "$1 A DAY", "small", GR)], E),
 "hungary": ("Prices doubled every 15 hours", [
    TX("HUNGARY · 1946", "PRICES DOUBLED", "clock", RED, sub="EVERY 15 HOURS"),
    TX("THE WORST INFLATION", "EVER RECORDED", "rain", RED),
    TC("MONTHLY INFLATION", 0, 4.19e16, lambda v: "{:,.0f}%".format(v) if v < 1e6 else "{:.1e}%".format(v).replace("e+", " × 10^"), None, WH, RED, "41.9 QUADRILLION %", 0.3),
    TX("HIGHEST BANKNOTE", "100 QUINTILLION", "pengo", WH, 0.9),
    TX("THE RECORD", "STILL TODAY", "pengo", RED, 0.9)], E),
 "zimbabwe": ("The 100 trillion dollar note", [
    TX("ZIMBABWE", "$100 TRILLION", "zim", GR, 0.9),
    TX("A ONE WITH", "14 ZEROS", "zim", WH, 0.9),
    TX("RELEASED", "JANUARY 2009", "zim", WH, 0.9),
    TX("A FEW MONTHS LATER", "ABANDONED", "rain", RED),
    TX("TODAY", "COLLECTOR'S ITEM", "zim", GR, 0.9)], E),
 "fifteen": ("A million dollars at $15 an hour", [
    TX("$15 AN HOUR → $1 MILLION", "32 YEARS", "person", RED),
    TT([("40", "HOURS / WEEK", WH), ("52", "WEEKS / YEAR", WH)]),
    TC("HOURS PER YEAR", 0, 2080, "n", "clock"),
    TC("TOTAL HOURS", 0, 66667, "n", "tower", WH, RED, "66,667 HOURS"),
    TX("", "BEFORE TAXES", "person", RED)], E),
 "trillion": ("A trillion seconds ago", [
    TX("1 TRILLION SECONDS AGO", "NO WRITING", "tablet", WH),
    TX("1 MILLION SECONDS", "≈ 11 DAYS", "clock", WH),
    TX("1 BILLION SECONDS", "≈ 31 YEARS", "clock", WH),
    TC("1 TRILLION SECONDS", 0, 31688, "{:,.0f} YEARS", "clock", WH, GR, "31,700 YEARS", 1.3),
    TX("WRITING WAS INVENTED", "≈ 5,000 YEARS AGO", "tablet", GR)], E),
 "inflation": ("Your cash is shrinking", [
    TX("YOUR $1,000", "IS SHRINKING", "stack", RED),
    TG("INFLATION 3% A YEAR", "stack"),
    TC("IN 10 YEARS IT BUYS", 1000, 744, "$", "small", WH, RED),
    TC("IN 20 YEARS IT BUYS", 744, 554, "$", "small", WH, RED, "-45%"),
    TB([("TODAY", 1000, WH), ("IN 20 YEARS", 554, RED)])], E),
 "mortextra": ("$100 extra on your mortgage", [
    TX("+$100 A MONTH", "SAVES $69,338", "house", GR),
    TG("$300K · 7% · 30 YEARS", "house", 0.9),
    TF("EVERY PAYMENT", "+$100", "bank", GR),
    TC("FINISHED", 360, 310, "MONTH {:.0f}", "house", WH, GR, "4 YEARS EARLY"),
    TC("INTEREST SAVED", 0, 69338, "$", "stack", WH, GR, "$69,338")], E),
 "startlate": ("The price of starting late", [
    TX("$1 MILLION BY 65", "START WHEN?", "person", WH),
    TX("START AT 25", "$381 / MONTH", "small", GR),
    TX("START AT 45", "$1,920 / MONTH", "stack", RED),
    TB([("AT 25", 381, GR), ("AT 45", 1920, RED)], "5×", RED),
    TX("AT 7% A YEAR", "START EARLY", "person", GR)], E),
 "lotto": ("The real price of the lottery", [
    TX("$20 A WEEK ON LOTTERY", "→ $207,621", "lotto", RED),
    TC("PER YEAR", 0, 1040, "$", "lotto"),
    TC("OVER 40 YEARS", 0, 41600, "$", "stack", WH, RED),
    TA("INVESTED", lambda y: ann(1040, .07, y), 40, "$207,621", lab_done="IF INVESTED"),
    TB([("SPENT", 41600, RED), ("INVESTED", 207621, GR)], "5×")], E),
 "rates": ("Same $1,000, different results", [
    TX("THE SAME $1,000", "$2,427 OR $17,449", "small", WH),
    TX("IT DEPENDS ON", "THE RETURN", "small", WH),
    TC("3% · 30 YEARS", 1000, 2427, "$", "small"),
    TC("7% · 30 YEARS", 1000, 7612, "$", "stack"),
    TB([("3%", 2427, WH), ("7%", 7612, WH), ("10%", 17449, GR)], "7×")], E),
 "milday": ("Spending $1 million a day", [
    TX("$1,000,000 EVERY DAY", "< 3 YEARS", "tower", RED),
    TX("", "-$1,000,000 / DAY", "rain", RED),
    TC("LEFT AFTER 1 YEAR", 1e9, 634750000, "$", "tower", WH, WH),
    TC("LEFT", 634750000, 0, "$", None, WH, RED, "2.7 YEARS"),
    TX("$1 TRILLION WOULD LAST", "2,738 YEARS", "tower", GR)], E),
 "bill100k": ("The $100,000 bill", [
    TX("IT EXISTED", "$100,000 BILL", "note100k", "#E9B949", 0.9),
    TX("PRINTED IN", "1934", "note100k", WH, 0.9),
    TS("BUT...", WH),
    TX("ONLY USED BETWEEN", "FEDERAL RESERVE BANKS", "bank", WH),
    TX("THE FACE", "WOODROW WILSON", "note100k", "#E9B949", 0.9)], [0.25, 0.2, 0.7, 0.3, 0.45]),
}

def get(name):
    title, tpls, ex = SP[name]
    return MV2(name, tpls, ex), title

if __name__ == "__main__":
    n = sys.argv.pop(1); v, title = get(n); main(v, title)
