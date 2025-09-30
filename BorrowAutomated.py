import requests
import json
import time
import winsound

def send():
    cookies = {
    }

    headers = {
    }

    json_data = {
        'loanCoin': 'ETH',
        'collateralCoin': 'BTC',
        'loanAmount': 10,
        'collateralAmount': 0.6232416,
        'spotCollateralAmount': 0,
        'earnCollateralAmount': 0.6232416,
    }

    response = requests.post(
        'https://www.binance.com/bapi/margin/v1/private/flexibleLoan/isolated/new/borrowing/borrow',
        cookies=cookies,
        headers=headers,
        json=json_data,
    )

    res = json.loads(response.text).get('success')
    print(json.loads(response.text))
    return res

while True:
    res = send()
    if res == False:
        print('failed')
        time.sleep(1)
        continue
    else:
        print('borrowed')
        winsound.Beep(2000, 500)
        break
