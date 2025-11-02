package com.example.dan.model;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.Table;

@Entity
@Table(name="paises")
public class Pais {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)

    private long id;
    @Column(nullable = false, unique = true,length = 100)
    private String nombre;
    @Column(length = 100)
    private String capital;

    //Constructores
    public Pais(){}

    public Pais(String nombre,String capital){
        this.nombre=nombre;
        this.capital=capital;
    }

    //Getter and Setter

    public Long getId(){
        return id;
    }
    public void setId(Long id){
        this.id=id;
    }

    public String getNombre(){
        return nombre;
    }
    public void setNombre(String nombre){
        this.nombre=nombre;
    }

    public String getCapital(){
        return capital;
    }
    public void setCapital(String capital){
        this.capital=capital;
    }






}
