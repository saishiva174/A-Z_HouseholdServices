from flask import url_for,redirect,render_template,request,flash,session
from app import db
from sqlalchemy import distinct
from models import Admin,AppUser,Customer,ServiceProfessional,Service,ServiceRequest
from datetime import date,datetime
import matplotlib.pyplot as plt
import io
import base64

def registerroutes(app,bcrypt):

    @app.route('/')
    def home_page(): 

        with app.app_context(): 
           db.drop_all()
           db.create_all()


        password="sai123"
        hashed_password=bcrypt.generate_password_hash(password)
        admin = Admin(username="saishiva",password=hashed_password)
        db.session.add(admin)
        db.session.flush()
    
        appuser=AppUser(username=admin.username,password=admin.password,priority=1)
        db.session.add(appuser)
        db.session.commit()



        hashed_password=bcrypt.generate_password_hash('sai')

        new_professional = ServiceProfessional(
        username='sai',
        name="sai shiva reddy",
        email='sai@gmail',
        password=hashed_password,
        service_type="Gardening",
        experience=7,
        phone_no=456567867,
        about='most experoenced i this field',
        location="chandur,Nalgonda",
        pincode=456787,
        verified=True,
        blocked=False
        )
        
            
        db.session.add(new_professional)
        db.session.flush()

        appuser=AppUser(username=new_professional.username,password=new_professional.password,priority=2,admin_id=1,professional_id=new_professional.id)
    
        db.session.add(appuser)
        db.session.commit()

        hashed_password=bcrypt.generate_password_hash('shiva')

        new_professional = ServiceProfessional(
        username='shiva',
        name="shiva reddy",
        email='shiva@gmail',
        password=hashed_password,
        service_type="Cleaning",
        experience=2,
        phone_no=9908645454,
        about='well known archi',
        location="munugode,Nalgonda",
        pincode=456789,
        verified=True,
        blocked=False
        )
        
            
        db.session.add(new_professional)
        db.session.flush()

        appuser=AppUser(username=new_professional.username,password=new_professional.password,priority=2,admin_id=1,professional_id=new_professional.id)
    
        db.session.add(appuser)
        db.session.commit()
        
        hashed_password=bcrypt.generate_password_hash('vinay')

        name='vinay'
        username='vinay'
        email='vinay@gmail.com'
        password=hashed_password
        phone=456789678
        
              
        customer=Customer(name=name,username=username,password=hashed_password,email=email,phone_no=phone)

              
                   
        db.session.add(customer)
        db.session.flush()

        appuser=AppUser(username=customer.username,password=customer.password,priority=3,admin_id=1,customer_id=customer.id)
             
        db.session.add(appuser)
        db.session.commit()
        
        hashed_password=bcrypt.generate_password_hash('vamsi')

        name='vamsi'
        username='vamsi'
        email='vamsi@gmail.com'
        password=hashed_password
        phone=456789678
        
              
        customer=Customer(name=name,username=username,password=hashed_password,email=email,phone_no=phone)

              
                   
        db.session.add(customer)
        db.session.flush()

        appuser=AppUser(username=customer.username,password=customer.password,priority=3,admin_id=1,customer_id=customer.id)
             
        db.session.add(appuser)
        db.session.commit()
        

        services = [
                 Service(name="Plumbing", base_price=100.00, time_required=2, description="General plumbing services"),
                Service(name="Electrical", base_price=120.00, time_required=1.5, description="Electrical repairs and installations"),
                Service(name="Cleaning", base_price=80.00, time_required=3, description="House cleaning services"),
                    ]
        db.session.bulk_save_objects(services)
        db.session.commit()

    
        return render_template('home_page.html')
   
      
    @app.route('/login/<int:priority>',methods=['GET','POST'])
    def login(priority):
        if request.method=='GET':
            if priority==1:
                return render_template('admin_login.html')
            elif priority==2:
                return render_template('professional_login.html')
            elif priority==3:
                return render_template('customer_login.html')
        elif request.method=='POST':
              
            username=request.form.get('username')
            password=request.form.get('password')

            user=AppUser.query.filter(AppUser.username==username).first()
    
            if user:
                if bcrypt.check_password_hash(user.password,password):
                    
                    session['user_id'] = user.customer_id or user.professional_id 
                    session['username'] = user.username
                    session['priority'] = user.priority
    
                 
                    if priority==3:
                        return redirect(url_for('customer_dashboard'))
                    elif priority==2:
                        prof=ServiceProfessional.query.get(user.professional_id)
                        if prof.verified:
                             return redirect(url_for('professional_dashboard'))
                        else:
                            session.clear()
                            if prof.blocked:
                                return "<h1> rejected by admin </h1>"
                            else:
                                return "<h1> not yet approved by admin </h1>"
                    else:
                        return "<h1> details incorrect </h1>"
            else:
                
                return "<h1>no user found </h1>"
            
              
              
    @app.route('/dashboard',methods=['GET','POST'])
    def admin_dashboard():
        if request.method=="POST":
            username=request.form.get('username')
            password=request.form.get('password')
             
            main_admin=AppUser.query.filter(AppUser.username==username).first()
            session['user_id'] = main_admin.id 
            session['username'] = main_admin.username
            session['priority'] = main_admin.priority
    
            
    
            if bcrypt.check_password_hash(main_admin.password,password):
                return render_template('admin_dash.html')
            else:
                return "<h1> Admin details incorrect </h1>"
        elif request.method=="GET":
                return render_template('admin_dash.html')
                
    @app.route('/customers')
    def customers():
        customers=Customer.query.filter().all()
        return render_template('customers.html')

    @app.route('/register/<int:priority>',methods=['POST','GET'])
    def register(priority):
        if request.method=='GET':
            if priority==2:
                return render_template('professional_register.html')
            elif priority==3:
                return render_template('customer_register.html')
        else:
            if priority==2:
                name=request.form.get('name')
                username = request.form.get('username')
                password = request.form.get('password')
                loc = request.form.get('address')
                pin = request.form.get('PIN')
                service_type = request.form.get('service_type')
                email=request.form.get('email')
                experience = request.form.get('experience_years')
                phone_no = request.form.get('phone')
                about = request.form.get('about')
                verified = False
                blocked = False
                
                hashed_password=bcrypt.generate_password_hash(password)

                new_professional = ServiceProfessional(
                username=username,
                name=name,
                email=email,
                password=hashed_password,
                service_type=service_type,
                experience=experience,
                phone_no=phone_no,
                about=about,
                location=loc,
                pincode=pin,
                verified=verified,
                blocked=blocked
                )
           
                professionals =ServiceProfessional.query.all()
                for prof in professionals:
                    if prof.username == username:
                        return "<h1>Username Already Exists, please use another username</h1>"
            
                db.session.add(new_professional)
                db.session.flush()

                appuser=AppUser(username=new_professional.username,password=new_professional.password,priority=2,admin_id=1,professional_id=new_professional.id)
    
                db.session.add(appuser)
                db.session.commit()
                return redirect(url_for('login',priority=2))
            elif priority==3:
                name=request.form.get('name')
                username=request.form.get('username')
                email=request.form.get('email')
                password=request.form.get('password')
                phone_no = request.form.get('phone')
                hashed_password=bcrypt.generate_password_hash(password)
              
                customer=Customer(name=name,username=username,password=hashed_password,email=email,phone_no=phone_no)
               
                customers = Customer.query.all()
                for cust in customers:
                    if cust.username == username:
                        return "<h1>Username Already Exists, please use another username</h1>"
              
                   
                db.session.add(customer)
                db.session.flush()

                appuser=AppUser(username=customer.username,password=customer.password,priority=3,admin_id=1,customer_id=customer.id)
             
                db.session.add(appuser)
                db.session.commit()

           
                   
                return redirect(url_for('login',priority=3))
            
             
    @app.route('/accounts/<type>',methods=['POST','GET']) 
    def accounts(type):
        if type=='services':
            services=Service.query.all()
            return render_template('services.html',services=services)
        elif type=='customer':
            customers=Customer.query.all()
            return render_template('customers.html',customers=customers)
        elif type=='professional':
            professionals=ServiceProfessional.query.filter(ServiceProfessional.verified==True,ServiceProfessional.blocked==False).all()
            return render_template('professionals.html',professionals=professionals)
        elif type=='approvals':
            professionals=ServiceProfessional.query.filter(ServiceProfessional.verified==False,ServiceProfessional.blocked==False).all()
            return render_template('proff_approvals.html',professionals=professionals)
        elif type=='requests':
            requests=ServiceRequest.query.all()
            return render_template('service_requests.html',requests=requests)

        else:
            return "errorr in ser"

    @app.route('/accounts/approve_prof/<int:id>',methods=['POST','GET'])
    def approve_prof(id):
        prof=ServiceProfessional.query.get(id)    
        prof.verified=True
        db.session.commit()
        return redirect(url_for('accounts',type='approvals'))


    @app.route('/accounts/block_prof/<int:id>',methods=['POST','GET'])
    def block_prof(id):
        prof=ServiceProfessional.query.get(id)    
        prof.blocked=True
        db.session.commit()
        return redirect(url_for('accounts',type='approvals'))
    

    @app.route('/add_service', methods=['GET', 'POST'])
    def add_service():
            if request.method=='GET':
                return render_template('add_service.html')
            elif request.method == 'POST':
                name = request.form['name']
                base_price = request.form['base_price']
                time_required = request.form['time_required']
                description = request.form['description']
                new_service = Service(name=name, base_price=base_price, time_required=time_required, description=description)
                db.session.add(new_service)
                db.session.commit()
                return redirect(url_for('accounts',type='services'))
            return render_template('admin_dash.html')
   
    @app.route('/edit_service/<int:service_id>', methods=['GET', 'POST'])
    def edit_service(service_id):
        service = Service.query.get(service_id)
       
        if request.method=='GET':
            return render_template('edit_service.html',service=service)
       
   
   
   
    @app.route('/update_service/<int:service_id>', methods=['POST'])
    def update_service(service_id):
        service = Service.query.get(service_id)
        service.name = request.form['name']
        service.base_price = request.form['base_price']
        service.time_required = request.form['time_required']
        service.description = request.form['description']
        db.session.commit()
        return redirect(url_for('accounts',type='services'))
    
    @app.route('/delete_service/<int:service_id>', methods=['GET', 'POST'])
    def delete_service(service_id):
        service = Service.query.get(service_id)
        db.session.delete(service)
        db.session.commit()
        return redirect(url_for('accounts',type='services'))
    


    @app.route('/customer_dashboard')
    def customer_dashboard():
        customer_id = session['user_id']  # Assume customer is logged in
        customer = Customer.query.get(customer_id)
    
        requests = ServiceRequest.query.filter_by(customer_id=customer_id).all()
        Requests=[]
        for req in requests:
            id=req.id
            service=Service.query.filter_by(id=req.service_id).first()
            status=req.service_status
            date_of_completion=req.date_of_completion
            proff=ServiceProfessional.query.filter_by(id=req.professional_id).first()
            if proff:
                Requests.append({'id':id,'service':service.name,'status':status,'phone':proff.phone_no,'proff':proff.name,'date_of_completion':date_of_completion})
            else:
                Requests.append({'id':id,'service':service.name,'status':status,'phone':None,'proff':None,'date_of_completion':date_of_completion})

        service_list =db.session.query(distinct(Service.name)).all() # Fetch all services for creating new requests
        service_names=[name[0] for name in service_list]
        return render_template('customer_dash.html',customer=customer,requests=Requests,service_names=service_names)
    


    @app.route('/professional_dashboard')
    def professional_dashboard():
        prof_id = session['user_id']
        prof = ServiceProfessional.query.get(prof_id)
        service_name = prof.service_type
        service_ids = [s.id for s in Service.query.filter_by(name=service_name).all()]
        print(service_ids)
# The corrected part: Use a single join query to fetch all data
        relevant_requests = (
        ServiceRequest.query
        .join(Customer, ServiceRequest.customer_id == Customer.id)
        .filter(ServiceRequest.service_id.in_(service_ids))
        .with_entities(
            ServiceRequest.id,
            ServiceRequest.professional_id,
            ServiceRequest.service_status,
            ServiceRequest.location,
            ServiceRequest.date_of_request,
            ServiceRequest.rating,
            ServiceRequest.date_of_completion,
            Customer.name.label('customer_name'),
            Customer.phone_no.label('phone')
            )
            .all()
            )
        today=date.today()
    
        print(relevant_requests)
        today_requests = []
        future_requests=[]
        closed_requests=[]
        accepted_requests=[]
        for req in relevant_requests:
            if req.date_of_request==today and not req.professional_id:
                today_requests.append({
            'id': req.id,
            'customer_name': req.customer_name,
            'status': req.service_status,
            'phone': req.phone,
            'location': req.location,
            })
            elif req.service_status=="closed" and req.professional_id==prof_id:
                 closed_requests.append({
            'id': req.id,
            'customer_name': req.customer_name,
            'status': req.service_status,
            'phone': req.phone,
            'location': req.location,
            'date_of_completion':req.date_of_completion,
            'rating':req.rating
            })
            elif req.service_status=="accepted" and req.professional_id==prof_id:

                accepted_requests.append({
            'id': req.id,
            'customer_name': req.customer_name,
            'status': req.service_status,
            'phone': req.phone,
            'location': req.location,
            'date_of_request':req.date_of_request
            })
            elif not req.professional_id:
                 future_requests.append({
            'id': req.id,
            'customer_name': req.customer_name,
            'status': req.service_status,
            'phone': req.phone,
            'location': req.location,
            'date_of_request':req.date_of_request
            })

    

        return render_template('professional_dash.html',professional=prof,today_requests=today_requests,future_requests=future_requests,closed_requests=closed_requests,accepted_requests=accepted_requests)

        


 
    @app.route('/create_request/<int:service_id>', methods=['GET', 'POST'])
    def create_request(service_id=None):
        if request.method == 'POST':
          
            date_of_request_str = request.form.get('date_of_request')
            location=request.form.get('location')
            date_of_request = datetime.strptime(date_of_request_str, '%Y-%m-%d').date()

            new_request = ServiceRequest(
                service_id=service_id,
                customer_id=session['user_id'],  # Ensure this is correctly set
                date_of_request=date_of_request,
                service_status='requested',
                location=location
            )
            db.session.add(new_request)
            db.session.commit()

        # Fetch the service and notify professionals
            service = Service.query.get(service_id)
            professionals = ServiceProfessional.query.filter_by(service_type=service.name, verified=True, blocked=False).all()
            
            return redirect(url_for('customer_dashboard'))

        services = Service.query.all()
        return redirect(url_for('customer_dashboard'))

    @app.route('/accept_request/<int:req_id>',methods=['GET','POST'])
    def accept_request(req_id):
        request=ServiceRequest.query.filter(ServiceRequest.id==req_id).first()
        request.service_status="accepted"
        request.professional_id=session['user_id']
        print("called")
        db.session.commit()
        return redirect(url_for('professional_dashboard'))

    @app.route('/edit_request/<request_id>',methods=['GET','POST'])
    def edit_request():
        pass

    @app.route('/cancel_request/<request_id>',methods=['GET','POST'])
    def cancel_request(request_id):
        request=ServiceRequest.query.get(request_id)
        db.session.delete(request)
        db.session.commit()
        return redirect(url_for('customer_dashboard'))
        

    @app.route('/close_request/<int:request_id>', methods=['GET', 'POST'])
    def close_request(request_id):
        service_request = ServiceRequest.query.get(request_id)
    
        if service_request:
            if request.method == 'POST':  # Correctly using Flask's request object
                review = request.form.get('review')
                rating = int(request.form.get('rating'))
            
            # Update the service request
                service_request.service_status = 'closed'
                service_request.date_of_completion = datetime.now().date()
                service_request.remarks = review
                service_request.rating = rating

            # Update the professional's rating
                professional = service_request.professional
                if professional:
                    total_rating = professional.rating * professional.rating_count
                    new_total_rating = total_rating + rating
                    professional.rating_count += 1
                    professional.rating = new_total_rating / professional.rating_count
            
                db.session.commit()
            
                return redirect(url_for('customer_dashboard'))
        
            return render_template('close_request.html', request=service_request)
        return redirect(url_for('customer_dashboard'))


    @app.route('/boook_service/<service_name>')
    def book_service(service_name): 

        services=Service.query.filter(Service.name==service_name).all()
        return render_template('book_service.html',services=services,service_name=service_name)
    @app.route('/logout')
    def logout():
        session.clear()
        return render_template('home_page.html')
    
   
    @app.route('/search_services', methods=['GET'])
    def search_services():
        search_type = request.args.get('search_type')
        search_term = request.args.get('search_term')
    
        search_results = []

        if search_type and search_term:
            if search_type == 'name':
                search_results = Service.query.filter(Service.name.ilike(f'%{search_term}%')).all()
            elif search_type == 'location':
                search_results = Service.query.join(ServiceProfessional, Service.name == ServiceProfessional.service_type).filter(ServiceProfessional.location.ilike(f'%{search_term}%')).all()
            elif search_type == 'pin_code':
                search_results = Service.query.join(ServiceProfessional, Service.name == ServiceProfessional.service_type).filter(ServiceProfessional.pincode.ilike(f'%{search_term}%')).all()

        return render_template('service_ss.html',services=search_results)
    


    @app.route('/servive_requests')
    def service_requests():
        return render_template('service_requests.html',requests=requests)
    

 

    @app.route('/cust_summary')
    def cust_summary():
        customer_id = session['user_id']
    
        # Calculate the number of requested, closed, and accepted requests
        num_requested = ServiceRequest.query.filter_by(customer_id=customer_id, service_status='Pending').count()
        num_closed = ServiceRequest.query.filter_by(customer_id=customer_id, service_status='Completed').count()
        num_accepted = ServiceRequest.query.filter_by(customer_id=customer_id, service_status='Accepted').count()

        request_data = [num_requested, num_closed, num_accepted]
        labels = ['Requested', 'Closed', 'Accepted']

    # Create the bar chart using Matplotlib
        fig, ax = plt.subplots()
        ax.bar(labels, request_data, color=['blue', 'green', 'orange'])
        ax.set_xlabel('Request Status')
        ax.set_ylabel('Number of Requests')
        ax.set_title('Service Request Summary')

    # Save the chart to a BytesIO object
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        chart_base64 = base64.b64encode(buf.getvalue()).decode()

        return render_template('cust_summary.html', chart_base64=chart_base64)



    @app.route('/prof_summary')
    def prof_summary():
        professional_id = session['user_id']
    
    # Calculate the number of received, closed, and rejected requests
        num_received = ServiceRequest.query.filter_by(service_status='Pending').count()+ServiceRequest.query.filter_by(professional_id=professional_id, service_status='Accepted').count()
        num_closed = ServiceRequest.query.filter_by(professional_id=professional_id, service_status='Completed').count()
        num_rejected = ServiceRequest.query.filter_by(service_status='Rejected').count()

        request_data = [num_received, num_closed, num_rejected]
        labels = ['Received', 'Closed', 'Rejected']

    # Create the bar chart using Matplotlib
        fig, ax = plt.subplots()
        ax.bar(labels, request_data, color=['blue', 'green', 'red'])
        ax.set_xlabel('Request Status')
        ax.set_ylabel('Number of Requests')
        ax.set_title('Service Request Summary')

    # Save the chart to a BytesIO object
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        chart_base64 = base64.b64encode(buf.getvalue()).decode()

        return render_template('prof_summary.html', chart_base64=chart_base64)