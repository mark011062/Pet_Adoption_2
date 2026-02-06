\# Pet Adoption Warehouse ERD



Entities:



1\. shelters  

&nbsp;  id (PK)  

&nbsp;  name  

&nbsp;  city  

&nbsp;  state  



2\. animals  

&nbsp;  id (PK)  

&nbsp;  external\_id  

&nbsp;  name  

&nbsp;  species  

&nbsp;  breed  

&nbsp;  sex  

&nbsp;  age\_months  

&nbsp;  shelter\_id (FK → shelters.id)  

&nbsp;  intake\_date  

&nbsp;  outcome\_date  

&nbsp;  outcome\_type  



Relationships:



1\. One shelter has many animals.

2\. Each animal belongs to zero or one shelter.



You can import this structure into dbdiagram.io or another tool to create a visual diagram.



