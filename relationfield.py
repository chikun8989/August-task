#  foreign key(one to many )

class Order(models.Model):
    customer = models.Foreignkey(Customer,on_delete = models.CASCADE)
    
# one to one 

class Profile(models.Model):
    user = models.OneToOneField(User,on_delete = models.CASCADE)
    
# many to one 
class Course(models.Model):
    students = models.ManyToManyField(Student)