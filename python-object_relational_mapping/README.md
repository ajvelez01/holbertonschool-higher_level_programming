# Python - Object-relational mapping

Scripts that connect Python to MySQL using MySQLdb and SQLAlchemy.

## Files

- `0-select_states.py`: lists all states from the `hbtn_0e_0_usa` database, sorted by id.
- `1-filter_states.py`: lists states whose name starts with N from the `hbtn_0e_0_usa` database, sorted by id.
- `2-my_filter_states.py`: displays the states whose name matches the argument from the `hbtn_0e_0_usa` database, sorted by id.
- `3-my_safe_filter_states.py`: displays the states whose name matches the argument, using a parameterized query safe from SQL injection, sorted by id.
- `4-cities_by_state.py`: lists all cities with their state names from the `hbtn_0e_4_usa` database, sorted by id.
- `5-filter_cities.py`: lists all cities of the state given as argument from the `hbtn_0e_4_usa` database, sorted by id.
- `model_state.py`: defines the State class, mapped to the states table, using SQLAlchemy.
- `7-model_state_fetch_all.py`: lists all State objects from the `hbtn_0e_6_usa` database using SQLAlchemy, sorted by id.
- `8-model_state_fetch_first.py`: prints the first State object from the `hbtn_0e_6_usa` database, or `Nothing` if the table is empty.
- `9-model_state_filter_a.py`: lists all State objects whose name contains the letter a from the `hbtn_0e_6_usa` database, sorted by id.
- `10-model_state_my_get.py`: prints the id of the State whose name is given as argument, or `Not found`, using a parameterized query.
- `11-model_state_insert.py`: adds the State Louisiana to the `hbtn_0e_6_usa` database and prints its new id.
- `12-model_state_update_id_2.py`: changes the name of the State with id 2 to New Mexico in the `hbtn_0e_6_usa` database.
- `13-model_state_delete_a.py`: deletes all State objects whose name contains the letter a from the `hbtn_0e_6_usa` database.
- `14-model_city_fetch_by_state.py`: prints all City objects from the `hbtn_0e_14_usa` database, sorted by cities.id.
