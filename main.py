def load_documents(filename):
    with open(filename, "r") as file:
        text = file.read().lower()
        documents = text.split("\n")
    return documents


def build_index(documents):
    index = {}
    
    for i, doc in enumerate(documents):
        words = doc.split()
        
        for word in words:
            if word not in index:
                index[word] = []
            
            index[word].append(i)
    
    return index


def search(query, documents, index):
    query = query.lower()
    
    if query not in index:
        print("No results found")
        return
    
    results = index[query]
    
    print("\nSearch Results:\n")
    
    for i in results:
        print("-", documents[i])


def main():
    documents = load_documents("documents.txt")
    
    index = build_index(documents)
    
    query = input("Enter search word: ")
    
    search(query, documents, index)


main()