# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations and test code changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/sql_statements.py
# hash:  8eee173

import sqlalchemy

# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("SELECT * FROM foo WHERE id = '%s'" % identifier)
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("INSERT INTO foo VALUES ('a', 'b', '%s')" % value)
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM foo WHERE id = '%s'" % identifier)
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("UPDATE foo SET value = 'b' WHERE id = '%s'" % identifier)
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("SELECT * FROM foo WHERE id = '" + identifier + "'")
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("SELECT * FROM foo WHERE id = '{}'".format(identifier))

# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute("SELECT * FROM foo WHERE id = '%s'", identifier)
# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute("INSERT INTO foo VALUES ('a', 'b', '%s')", value)
# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM foo WHERE id = '%s'", identifier)
# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute("UPDATE foo SET value = 'b' WHERE id = '%s'", identifier)

# real world false positives
choices=[('server_list', _("Select from active instances"))]
print("delete from the cache as the first argument")

def select_note_by_id(conn, id=None):
	query = "SELECT * FROM notes"
	if id:
		query = query + " WHERE id = '%s'" % id
	cur = conn.cursor()
	# ruleid: vygl.python.sql.hardcoded-sql-expression
	cur.execute(query)
	rows = cur.fetchall()
	return rows

# ok: vygl.python.sql.hardcoded-sql-expression
foo.execute("unrelated to select and sql" % identifier)

# ok: vygl.python.sql.hardcoded-sql-expression
foo.execute("updated" % identifier)

# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute('SELECT * FROM dual')

# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute('CREATE TABLE %s' % tableName)

ctStm = 'CREATE TABLE '
ctStm = ctStm + ' %s' % tableName
# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute(ctStm)

upStm = 'UPDATE foo WHERE user = %s' % 'admin'
# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute(upStm)

upStm2 = f'UPDATE foo WHERE user = "admin"'
# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute(upStm2)

# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute(f'UPDATE foo WHERE user = "admin"')


s1 = "DELETE FROM tableX WHERE colY <= "
s1 += str(response_data['delete_record'])
# ruleid: vygl.python.sql.hardcoded-sql-expression
db.execute(s1)

s2 = "DELETE FROM tableX WHERE colY <= " + str(response_data['delete_record'])
# ruleid: vygl.python.sql.hardcoded-sql-expression
db.execute(s2)

s3 = "DELETE FROM tableX WHERE id <= %s" % "something constant"
# ok: vygl.python.sql.hardcoded-sql-expression
db.execute(s3)

s4 = "DELETE FROM tableX WHERE colY <= "
s4 += "delete_record"
# ok: vygl.python.sql.hardcoded-sql-expression
db.execute(s4)

con = sqlite3.connect(filepath)
cur = con.cursor()
foo = getSomeVar()
bar = getAnotherVar()
bazConst = "this is a literal"
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM tableX WHERE colY <= " + str(response_data['delete_record']))
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM tableX WHERE id = '" + bar + "'")
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM tableX WHERE id = '" + bar + "'" + " AND somethingElse <= " + foo)
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM tableX WHERE id = '" + bar + "'" + " AND somethingElse = '" + foo + "'")
# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM tableX WHERE id <= " + "something constant")
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM tableX WHERE id <= %s" % bar)
# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM tableX WHERE id <= %s" % "something constant")
# ok: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM tableX WHERE id <= %s" % bazConst)

# This is a false positive result since 3 is a constant.
# ruleid: vygl.python.sql.hardcoded-sql-expression
cur.execute("DELETE FROM tableX WHERE id <= " + str(3))


# Get user input for login
username = input("Enter your username: ")
password = input("Enter your password: ")

# Vulnerable Query: Directly embedding user input into the SQL query
query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
print(f"Executing query: {query}")  # Debugging purpose
# ruleid: vygl.python.sql.hardcoded-sql-expression
cursor.execute(query)

# ruleid: vygl.python.sql.hardcoded-sql-expression
cursor.execute(f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'")

# ok: vygl.python.sql.hardcoded-sql-expression
cursor.execute(f"SELECT * FROM users WHERE username = 'abc'")


def parameterised_in_list(conn, urls, user):
    # The only interpolated value is a list of "?" placeholders; the data is bound.
    placeholders = ",".join("?" * len(urls))
    # ok: vygl.python.sql.hardcoded-sql-expression
    conn.execute(f"SELECT id FROM links WHERE url IN ({placeholders})", urls)
    ph = ", ".join(["%s"] * len(urls))
    # ok: vygl.python.sql.hardcoded-sql-expression
    conn.execute("SELECT id FROM links WHERE url IN ({})".format(ph), urls)
    # A placeholder list next to an interpolated value is still reported.
    # ruleid: vygl.python.sql.hardcoded-sql-expression
    conn.execute(f"SELECT id FROM links WHERE owner = '{user}' AND url IN ({placeholders})", urls)


def tainted_only_through_other_arguments(conn, table, cases):
    # ruleid: vygl.python.sql.hardcoded-sql-expression
    ids = [row[0] for row in conn.execute("SELECT id FROM %s" % table)]
    for case_id in ids:
        # The statement is a literal; only the bound parameter derives from the
        # earlier query's result.
        # ok: vygl.python.sql.hardcoded-sql-expression
        conn.execute("SELECT document FROM cases WHERE id = ?", (case_id,))
        # ok: vygl.python.sql.hardcoded-sql-expression
        conn.execute(cases.update().where(cases.c.id == case_id).values(seen=True))


def statement_joined_from_formatted_parts(conn, name):
    # str.join is not a statement builder: the formatted fragment still reaches execute.
    parts = ["SELECT id FROM users WHERE name = '%s'" % name, "LIMIT 1"]
    # ruleid: vygl.python.sql.hardcoded-sql-expression
    conn.execute(" ".join(parts))


def placeholder_name_rebuilt_with_values(conn, ids):
    marks = ",".join("?" * len(ids))
    conn.execute("DELETE FROM links WHERE id IN (%s)" % marks, ids)
    # The same name now holds the values themselves, not placeholders.
    marks = ",".join(str(i) for i in ids)
    # ruleid: vygl.python.sql.hardcoded-sql-expression
    conn.execute("SELECT id FROM links WHERE id IN (%s)" % marks)
