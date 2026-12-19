1. Why is LibraryItem abstract, and what happens if DVD forgets to implement late_fee()?

LibraryItem is a blueprint for other classes, not a class that we want to instantiate directly.
It provides common functionality such as title, item ID, and availability, while child classes provide their own specific functionality, such as calculating late fees.

If DVD forgets to implement late_fee(), Python will throw the following error when we try to create an object:
TypeError: Can't instantiate abstract class DVD with abstract method late_fee

Reason: We have defined late_fee() as an abstract method using @abstractmethod. Therefore, every concrete child class must override this method and provide its own implementation before we can create an object.


2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

If we try to access item.__available from outside the class, Python will throw the following error:
AttributeError: 'Book' object has no attribute '__available'
Reason: __available is a private attribute. This makes it difficult to access directly from outside the class.
Instead, we use the public method is_available() to check its value.

3. What is the difference between LibraryItem.total_items and self.title?

LibraryItem.total_items is a class variable.
It belongs to the class rather than an individual object. It is shared by all instances of the class and maintains the total number of library items created.
self.title is an instance variable.
It belongs to a particular object. Each object has its own title, and its value can differ between objects.

In short: Class variable → Shared data across instances. Instance variable → Object-specific data.