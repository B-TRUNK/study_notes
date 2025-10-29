"""
- there are two architectures in backend

1 - Monolithic Arch:
	a - user interface
	b - business interface
	c - data interface
are all in one module

2 - Microcervices Arch:
	a - UI Micriservice
	b - Backend Microservices (each must be fully independent) 
*easier maintenance
*easier flow(api calls)

- what is a headless systems
 backend apis are exposed in frontends(iOS, Andriod)


** important : revise OSI ' 7' Network layers, IP  ,
 Web Servers(nginx, apache), HTTP verbs(POST, GET, PUT, PATCH, DELETE),
 request headers, respond status codes,

3 - Django complete web flow:
	1 - http request is done at browser(client side)
	2 - request travels through the OSI to reach the server
	3 - server translates the request
	4 - server routes the request to the correct folder
 	5 - Django is already on the server redirects the request
		to the right function(either class/view based function)
	6 - function runs and refer its context data in a HTML
	7 - server responds with this HTML back through OSI to client side
	8 - browser is rendering the HTML response 

*** but we will deal with json instead of HTML

4 - restfull vs restless protocols


"""
