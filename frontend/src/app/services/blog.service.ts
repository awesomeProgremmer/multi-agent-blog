import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class BlogService {
 private apiUrl = 'http://localhost:8000/api/generate';
  constructor(private http: HttpClient) { }

  generateBlog(topic:string): Observable <any>{

    return this.http.post(this.apiUrl,{topic});

  }
}
