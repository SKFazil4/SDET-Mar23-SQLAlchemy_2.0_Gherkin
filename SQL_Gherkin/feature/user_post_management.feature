Feature: User and Post Management with SQL Expressions
  To manage users, profiles, posts, and tags in the database
  As an admin
  I want to insert, update, and delete records using SQL Expressions

  Scenario: Insert a new user and profile
    Given I have user data with username "john_doe" and email "johndoe@example.com"
    And I have profile data with bio "Hello, I am John Doe"
    When I insert the user and profile using SQL Expressions
    Then the user and profile should exist in the database

  Scenario: Update a user's email
    Given I have an existing user with username "john_doe"
    When I update the user's email to "john_doe_new@example.com" using SQL Expressions
    Then the user's email should be updated in the database as "john_doe_new@example.com"

  Scenario: Delete a post
    Given I have an existing post titled "Infrastructure as Code"
    When I delete the post using SQL Expressions
    Then the post should no longer exist in the database