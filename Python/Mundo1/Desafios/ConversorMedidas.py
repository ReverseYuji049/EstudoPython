metros = float(input('Digite a medida em metros: '))

cm = metros * 100
mm = metros * 1000

print("{} m --> {:.0f} cm".format(metros, cm))
print("{} m --> {:.0f} mm". format(metros, mm))
