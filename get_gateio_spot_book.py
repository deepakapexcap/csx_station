# coding: utf-8
import requests

def gateio_spot_book(symbol):
    host = "https://api.gateio.ws"
    prefix = "/api/v4"
    headers = {'Accept': 'application/json', 'Content-Type': 'application/json'}

    url = '/spot/order_book'
    query_param = f'currency_pair={symbol}_USDT'
    r = requests.request('GET', host + prefix + url + "?" + query_param, headers=headers)
    response = r.json()
    return  response



