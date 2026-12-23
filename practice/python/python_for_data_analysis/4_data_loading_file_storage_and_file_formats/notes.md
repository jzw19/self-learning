This covers Chapter 6
Note that this is effectively a continuation of Chapter 5, so the content is delivered in the context of the pandas library

## Important functions for reading and writing data in text format:
- read_csv
- read_table
- read_json
- read_excel
- read_sql

Optional arguments for the functions above typically fall into one of these usage categories:
- Indexing
- Type inference and data conversion
- Datetime parsing
- Iterating
- Unclean data issues

## Other Notes
- read_* functions allow you to specify a delimiter, so it can be used for files that use a character other than the comma to delimit values
- Python has many libraries for handling JSON data, including the built-in `json` library.
  - Use `json.loads(str)` to convert a JSON string to a Python object
  - Use `json.dumps(object)` to convert a Python object to a JSON string
- Pandas also provides a `read_json`, which is convenient for conversion between Series/DataFrame and JSON
- For handling XML files, the `lxml` library is generally faster, though there are other libraries that can better handle malformed data, like Beautiful Soup and `html5lib``

- Python has a built-in library called `pickle`, which is for efficient storage and handling (a.k.a. serialization) of data in binary format
  - CAUTION: `pickle` is only recommended as a short-term storage format, as it is difficult to guarantee that the format will be stable over time. That is to say, an object pickled today may not unpickle with a lat
- HDF5 is another well-regarded file format intended for storing large quantities of scientific array data.
  - HDF stands for "Hierarchical Data Format"
  - HDF5 supports on-the-fly compression with a varienty of compression modes, enabling data with repeated patterns to be stored more efficiently
  - HDF5 is suited for very large datasets that wouldn't otherwise fit into memory
  - CAUTION: HDF5 is _not_ a database. It is best suited for write-once, read-many datasets. While data can be added to a file at any time, if multiple writers do so simultaneously, the file can become corrupted

- For HTTP requests, the recommended package is `requests`

- For note-taking and small experimental purposes, use Python's built-in `sqlite3` to create and handle a small SQLite database
  - Then use `pandas.read_sql(sql_string, db)` to read query results into a DataFrame