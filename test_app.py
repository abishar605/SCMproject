from app import app

def test_home_page():
    tester = app.test_client()
    response = tester.get('/')
    assert response.status_code == 200

def test_add_item():
    tester = app.test_client()
    response = tester.post('/add', data={
        'name': 'Pen',
        'quantity': 10
    }, follow_redirects=True)
    assert response.status_code == 200

def test_delete_item():
    tester = app.test_client()
    tester.post('/add', data={
        'name': 'Book',
        'quantity': 5
    })
    response = tester.get('/delete/Book', follow_redirects=True)
    assert response.status_code == 200