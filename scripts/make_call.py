import plivo

client = plivo.RestClient('<auth-id>','<auth-token>')
response = client.calls.create(
    from_='+14692463987',
    to_='+917975218694',
    answer_url='https://abc123.ngrok-free.app/ivr/language?ngrok-skip-browser-warning=1',
    answer_method='GET', )
print(response)