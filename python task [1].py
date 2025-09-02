temperature=25
if temperature>=30:
    print('its a hot day. sat hydrated')
elif 20<= temperature <= 29:
    print('its a warm day. Enjoy the weather')
elif 10<= temperature <= 19:
    print('its a cool day . wear a jacket')
else:
    print('its a cold day . stay warm')
for x in range(1,21):
    if x %3==0:
        print(x)
