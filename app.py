import utils.session
import streamlit as st
import pandas as pd
import random

# ------------------- #
# ✅ Utility Functions
# ------------------- #

def initialize_library():
    """Initialize the library in session state if not already present."""
    if "library" not in st.session_state:
        st.session_state.library = []

def add_book(title, author, genre, status):
    """Add a new book to the library."""
    if not title or not author or not genre:
        st.error("❌ All fields are required!")
        return
    book = {"ID": random.randint(1000, 9999), "Title": title, "Author": author, "Genre": genre, "Status": status}
    st.session_state.library.append(book)
    st.success(f"✅ Book '{title}' added successfully!")

def delete_book(book_id):
    """Delete a book by ID."""
    st.session_state.library = [book for book in st.session_state.library if book["ID"] != book_id]
    st.warning(f"🗑️ Book with ID {book_id} deleted!")

def mark_as_read(book_id):
    """Mark a book as read."""
    for book in st.session_state.library:
        if book["ID"] == book_id:
            book["Status"] = "Read"
            st.success(f"📗 Book '{book['Title']}' marked as Read!")

def display_library():
    """Display the library collection as a table."""
    if st.session_state.library:
        df = pd.DataFrame(st.session_state.library)
        df["Status"] = df["Status"].apply(lambda x: f"🟢 {x}" if x == "Read" else f"🔴 {x}")
        st.dataframe(df, use_container_width=True)
    else:
        st.info("📘 No books added yet.")

# ------------------------ #
# ✅ Page Functions (Views)
# ------------------------ #

def home_page():
    """Home Page View"""
    st.subheader("Welcome to **Your Personal Library Manager** 📖")
    st.write("Easily manage your books, track reading status, and organize your collection.")
    st.subheader("📌 **Your Library Collection**")
    display_library()

def add_book_page():
    """Add Book Page View"""
    st.subheader("📘 Add a New Book")
    title = st.text_input("📖 Book Title")
    author = st.text_input("✍️ Author Name")
    genre = st.text_input("🏷️ Genre")
    status = st.selectbox("📌 Reading Status", ["Unread", "Read"])

    if st.button("➕ Add Book"):
        add_book(title, author, genre, status)

def search_book_page():
    """Search Book Page View"""
    st.subheader("🔎 Search Your Books")
    search_query = st.text_input("Enter book title, author, or genre")

    if search_query:
        results = [book for book in st.session_state.library if search_query.lower() in book["Title"].lower() or 
                   search_query.lower() in book["Author"].lower() or search_query.lower() in book["Genre"].lower()]
        if results:
            st.dataframe(pd.DataFrame(results), use_container_width=True)
        else:
            st.warning("❌ No matching books found.")

def mark_as_read_page():
    """Mark as Read Page View"""
    st.subheader("📗 Mark a Book as Read")
    book_ids = [book["ID"] for book in st.session_state.library if book["Status"] == "Unread"]

    if book_ids:
        book_id = st.selectbox("Select Book ID", book_ids)
        if st.button("✔️ Mark as Read"):
            mark_as_read(book_id)
    else:
        st.info("📘 No unread books available!")

def delete_book_page():
    """Delete Book Page View"""
    st.subheader("🗑️ Delete a Book")
    book_ids = [book["ID"] for book in st.session_state.library]

    if book_ids:
        book_id = st.selectbox("Select Book ID to Delete", book_ids)
        if st.button("❌ Delete Book"):
            delete_book(book_id)
    else:
        st.info("📘 No books available to delete!")

# ------------------------ #
# ✅ Streamlit UI & Routing
# ------------------------ #

# Initialize Library
initialize_library()

# Sidebar Navigation
st.sidebar.title("📚 Library Manager")
option = st.sidebar.radio("Select an option", ["🏠 Home", "➕ Add Book", "🔍 Search Book", "✔️ Mark as Read", "❌ Delete Book"])

# Render Pages
st.title(option)
if option == "🏠 Home":
    home_page()
elif option == "➕ Add Book":
    add_book_page()
elif option == "🔍 Search Book":
    search_book_page()
elif option == "✔️ Mark as Read":
    mark_as_read_page()
elif option == "❌ Delete Book":
    delete_book_page()

