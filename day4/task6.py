try:
  login_name = input('Enter a login name:')
  if(login_name != 'root'):
    raise ValueError('Sorry your not a root user')
except Exception as eobj:
  print(eobj)
else:
  print('Login is Success')