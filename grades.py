def score_to_letter(score):
   scale=[(90,"A",4.0),(80,"B+",3.3),(70,"B-",2.7),(60,"C",2.0),(50,"D",1.0 )]
   for minimum,letter,points in scale:
      if score >= minimum:
      
       return letter,points

   return "F",0.0



def set_grade(conn,student_id,course_code,score):
     conn.execute("INSERT OR REPLACE INTO grades VALUES (?,?,?)",(student_id,course_code,score,))
     conn.commit()



def delete_grade(conn,student_id,course_code):
     cur=conn.execute("DELETE FROM grades WHERE student_id=? AND course_code=? ",(student_id,course_code,))
     conn.commit()
     return cur.rowcount>0


def calculate_gpa(conn,student_id):
    rows=conn.execute("""SELECT g.score ,c.credits FROM grades g JOIN courses c ON g.course_code=c.course_code WHERE g.student_id=?""",(student_id,)).fetchall()
    total_credits=sum(credits for _,credits in rows)
    if total_credits==0:
        return 0.0
    total_points=sum(score_to_letter(score)[1]*credits for score,credits in rows)
    return total_points/total_credits

