perm_code = 5

can_view = "Yes" if (perm_code & 1) != 0 else "No"
can_edit = "Yes" if (perm_code & 2) != 0 else "No"
can_delete = "Yes" if (perm_code & 4) != 0 else "No"

print(f"Code {perm_code} -> View: {can_view} | Edit: {can_edit} | Delete: {can_delete}")