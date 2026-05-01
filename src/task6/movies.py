import json

def validate_data(data):
    if 'list1' not in data or 'list2' not in data:
        return False
    
    for movie_list in [data['list1'], data['list2']]:    # Ikkala ro'yxatdagi elementlarni tekshiramiz
        if not isinstance(movie_list, list):
            return False
        
        for movie in movie_list:
            if not isinstance(movie, dict):
                return False
            if 'title' not in movie or 'year' not in movie:
                return False
            if not isinstance(movie['title'], str) or not isinstance(movie['year'], int):
                return False
    
    return True

def merge_and_sort_movies(data):
    combined_list = data['list1'] + data['list2']
  
    combined_list.sort(key=lambda x: x['year'])
    
    return {"list0": combined_list}

def main():
    try:
        with open('input.txt', 'r') as file:
            data = json.load(file)
        
        if not validate_data(data):
            print("Invalid input data")
            return
        
        result = merge_and_sort_movies(data)
        
        print(json.dumps(result, indent=2))
    
    except json.JSONDecodeError:
        print("Invalid JSON format")
    except FileNotFoundError:
        print("input.txt file not found")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
