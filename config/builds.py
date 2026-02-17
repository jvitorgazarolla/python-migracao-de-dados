def build_insert_query(params, fields, table):

    # filtered_fields = [field for field in fields if params.get(field) is not None]
    placeholders = [f"%({field})s" for field in fields]

    sql_insert = f"""
        INSERT INTO {table} ({', '.join(fields)}) 
        VALUES ({', '.join(placeholders)}) 
    """
    return sql_insert



def build_update_query(params, fields, table, where_field):
    # Filtrar campos que não são None e que não são a chave do WHERE
    filtered_fields = [
        field for field in fields 
        if params.get(field) is not None and field != where_field
    ]
    
    # Montar a parte do SET
    set_clause = ", ".join([f"{field} = %({field})s" for field in filtered_fields])
    
    # Query final
    sql_update = f"""
        UPDATE {table}
        SET {set_clause}
        WHERE {where_field} = %({where_field})s
    """
    
    return sql_update
