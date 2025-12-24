@pricing_discount
Feature: E-commerce Order Pricing Promotions for Double 11
  As a shopper
  I want the system to calculate my order total with applicable promotions
  So that I can understand how much to pay and what items I will receive

  Scenario: 20% discount applies
    Given For every 10 identical products:
    When a customer places an order with:
      | productName | quantity | unitPrice |
      | Sock     | 12        | 100       |
    Then the order summary should be:
      | totalAmount |
      | 1000         |
    And the customer should receive:
      | productName | quantity |
      | Sock     | 12        |

  Scenario: 20% discount applies for multiple situtation
    Given For every 10 identical products:
    When a customer places an order with:
      | productName | quantity | unitPrice |
      | Sock     | 27        | 100       |
    Then the order summary should be:
      | originalAmount | discount | totalAmount |
      | 2700           | 400      | 2300        |
    And the customer should receive:
      | productName | quantity |
      | Sock     | 27        |
      

  Scenario: Buy 10 different products
    Given 10 different products
    When a customer places an order with:
      | productName | category  | quantity | unitPrice |
      | A          | C1 | 1        | 100       |
      | B          | C2 | 1        | 100       |
      | C          | C3 | 1        | 100       |
      | D          | C4 | 1        | 100       |
      | E          | C5 | 1        | 100       |
      | F          | C6 | 1        | 100       |
      | G          | C7 | 1        | 100       |
      | H          | C8 | 1        | 100       |
      | I          | C9 | 1        | 100       |
      | J          | C10| 1        | 100       |
    Then the order summary should be:
      | totalAmount |
      | 1000         |
    And the customer should receive:
      | productName | quantity |
      | A         | 1        |
      | B         | 1        |
      | C         | 1        |
      | D         | 1        |
      | E         | 1        |
      | F         | 1        |
      | G         | 1        |
      | H         | 1        |
      | I         | 1        |
      | J         | 1        |

  