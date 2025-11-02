package com.example.dan.service;

import java.util.List;
import java.util.Optional;

import com.example.dan.model.Pais;

public interface PaisService {

    Pais crearPais(Pais pais);
    List<Pais> ObtenerPaises();
    Optional<Pais>ObtenerPaisById(Long id);
    Pais actualuizaPais (Long id,Pais pais);
    void eliminarPais(Long id);

}
