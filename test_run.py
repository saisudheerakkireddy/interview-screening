import traceback
try:
    import backend.main
    with open('success.txt', 'w') as f: f.write('SUCCESS\n')
except Exception as e:
    with open('error.txt', 'w') as f: f.write(traceback.format_exc())
