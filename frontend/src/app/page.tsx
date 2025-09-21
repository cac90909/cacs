// In frontend/app/page.tsx

// Define the shape of a Book object for TypeScript
type Book = {
  id: number;
  title: string;
  author: string;
  rating: number;
};

// This is an async component, so we can use await directly
export default async function HomePage() {
  // Fetch data from your FastAPI backend
  const res = await fetch('http://127.0.0.1:8000/books/', { cache: 'no-store' });
  const books: Book[] = await res.json();

  return (
    <main style={{ fontFamily: 'sans-serif', padding: '2rem' }}>
      <h1>My Book List</h1>
      <ul>
        {books.map((book) => (
          <li key={book.id}>
            <strong>{book.title}</strong> by {book.author} ({book.rating}/5)
          </li>
        ))}
      </ul>
    </main>
  );
}